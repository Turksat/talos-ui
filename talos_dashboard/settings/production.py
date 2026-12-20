"""
Hardened settings. NOTE: the project as a whole is NOT production ready yet;
see the "Project Status" section in README.md.
"""
import os

from django.core.exceptions import ImproperlyConfigured

from .base import *  # noqa


def _env_bool(name, default):
    return os.environ.get(name, str(default)).strip().lower() in ('1', 'true', 'yes', 'on')


DEBUG = False

if not SECRET_KEY or len(SECRET_KEY) < 50 or SECRET_KEY.startswith('change-me'):  # noqa: F405
    raise ImproperlyConfigured(
        'SECRET_KEY must be set to a random value of at least 50 characters. '
        'Generate one with: python -c "from django.core.management.utils import '
        'get_random_secret_key; print(get_random_secret_key())"'
    )

if not ALLOWED_HOSTS or '*' in ALLOWED_HOSTS:  # noqa: F405
    raise ImproperlyConfigured('ALLOWED_HOSTS must list explicit host names in production.')

# Serve over HTTPS (typically behind a TLS-terminating reverse proxy).
# Set DJANGO_SECURE_COOKIES=false only for isolated, plain-HTTP lab setups.
_secure = _env_bool('DJANGO_SECURE_COOKIES', True)
SESSION_COOKIE_SECURE = _secure
CSRF_COOKIE_SECURE = _secure

SECURE_SSL_REDIRECT = _env_bool('DJANGO_SECURE_SSL_REDIRECT', False)
SECURE_HSTS_SECONDS = int(os.environ.get('DJANGO_SECURE_HSTS_SECONDS', 0))
SECURE_HSTS_INCLUDE_SUBDOMAINS = SECURE_HSTS_SECONDS > 0
if _env_bool('DJANGO_BEHIND_PROXY', False):
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
