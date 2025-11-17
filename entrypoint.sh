#!/bin/sh
set -o errexit
set -o pipefail
set -o nounset

python manage.py migrate --noinput
python manage.py collectstatic --noinput

gunicorn lab_inventory_site.wsgi:application --bind 0.0.0.0:${PORT:-8000}