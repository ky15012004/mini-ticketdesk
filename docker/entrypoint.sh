#!/bin/sh
set -e

if [ "${RUN_MIGRATIONS:-0}" = "1" ]; then
    echo "Running Django migrations..."
    python src/manage.py migrate --noinput
fi

if [ "${SEED_DEMO_DATA:-0}" = "1" ]; then
    echo "Ensuring demo accounts exist..."
    python src/manage.py seed_initial_data
fi

exec "$@"
