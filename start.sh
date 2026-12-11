#!/usr/bin/env bash

set -e

python manage.py migrate

python manage.py loaddata projects.json

gunicorn ai_portfolio.wsgi:application