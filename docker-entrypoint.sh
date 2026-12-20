#!/bin/sh
set -e

# Run migrations
python manage.py migrate --noinput

# Create superuser if env vars are set and user doesn't exist yet.
# Values are read from the environment by Django itself (never interpolated
# into code), so special characters in the password cannot inject commands.
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    export DJANGO_SUPERUSER_EMAIL="${DJANGO_SUPERUSER_EMAIL:-admin@localhost}"
    python manage.py createsuperuser --noinput 2>/dev/null \
        && echo "Superuser created: $DJANGO_SUPERUSER_USERNAME" \
        || echo "Superuser already exists (or could not be created): $DJANGO_SUPERUSER_USERNAME"
fi

# Collect static files
python manage.py collectstatic --noinput

exec "$@"
