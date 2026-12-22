#!/bin/sh
set -e

if [ "${RUN_MIGRATIONS:-0}" = "1" ]; then
    echo "Running Django migrations..."
    python src/manage.py migrate --noinput
fi

exec "$@"
