#!/bin/sh
set -eu

if [ -n "${DATABASE_URL:-}" ]; then
  /bin/sh /app/core/scripts/wait-for-postgres.sh
fi

cd /app/backend
python manage.py migrate --noinput
python manage.py bootstrap_system_data
if [ -n "${DATABASE_URL:-}" ] && [ -f /app/core/db/init/002-bootstrap-reference-data.sql ]; then
  psql "${DATABASE_URL}" -v ON_ERROR_STOP=1 -f /app/core/db/init/002-bootstrap-reference-data.sql
fi
python manage.py runserver 0.0.0.0:8000
