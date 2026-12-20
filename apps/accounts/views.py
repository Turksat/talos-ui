import hashlib
import logging

from django.conf import settings as django_settings
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.cache import cache
from django.contrib.auth.models import User
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from .models import UserProfile

logger = logging.getLogger(__name__)


def _lockout_key(request, username):
    ip = request.META.get('REMOTE_ADDR', '')
    digest = hashlib.sha256(f'{username.lower()}|{ip}'.encode()).hexdigest()
    return f'login-failures:{digest}'


def _is_locked_out(key):
    limit = getattr(django_settings, 'LOGIN_MAX_FAILURES', 5)
    return limit > 0 and cache.get(key, 0) >= limit


def _register_failure(key):
    timeout = getattr(django_settings, 'LOGIN_LOCKOUT_SECONDS', 900)
    if not cache.add(key, 1, timeout):
        try:
            cache.incr(key)
        except ValueError:
            cache.set(key, 1, timeout)


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:overview')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        lockout_key = _lockout_key(request, username)
        if _is_locked_out(lockout_key):
            logger.warning('Login locked out for user %s from %s', username, request.META.get('REMOTE_ADDR'))
            messages.error(request, 'Too many failed login attempts. Please try again later.')
            return render(request, 'accounts/login.html', {
                'oidc_enabled': getattr(django_settings, 'OIDC_ENABLED', False),
                'ldap_enabled': getattr(django_settings, 'LDAP_ENABLED', False),
            }, status=429)
        try:
            user = authenticate(request, username=username, password=password)
        except Exception:
            # Do not leak backend details (LDAP/OIDC errors) to the client.
            logger.exception('Authentication error for user %s', username)
            messages.error(request, 'Authentication service error. Please try again later.')
            user = None

        if user:
            cache.delete(lockout_key)
            login(request, user)
            next_url = request.GET.get('next', '/')
            if not url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                next_url = '/'
            return redirect(next_url)
        else:
            _register_failure(lockout_key)
            if not messages.get_messages(request):
                messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html', {
        'oidc_enabled': getattr(django_settings, 'OIDC_ENABLED', False),
        'ldap_enabled': getattr(django_settings, 'LDAP_ENABLED', False),
    })


@require_POST
def logout_view(request):
    # POST-only so a third-party page cannot log users out via a GET (CSRF).
    logout(request)
    return redirect('accounts:login')


@login_required
def profile_view(request):
    profile = request.user.profile
    if request.method == 'POST' and profile.is_admin:
        user_id = request.POST.get('user_id')
        role = request.POST.get('role')
        if user_id and role in dict(UserProfile.ROLE_CHOICES):
            try:
                target = UserProfile.objects.get(user_id=user_id)
                target.role = role
                target.save()
                messages.success(request, 'Role updated.')
            except UserProfile.DoesNotExist:
                messages.error(request, 'User not found.')
        return redirect('accounts:profile')

    users = UserProfile.objects.select_related('user').all() if profile.is_admin else None
    return render(request, 'accounts/profile.html', {'users': users, 'profile': profile})
