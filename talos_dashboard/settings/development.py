from django.core.management.utils import get_random_secret_key

from .base import *  # noqa

DEBUG = True

# Throwaway key for local development only (sessions reset on restart).
if not SECRET_KEY:  # noqa: F405
    SECRET_KEY = get_random_secret_key()

# In development, allow all hosts
ALLOWED_HOSTS = ['*']

# Email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
