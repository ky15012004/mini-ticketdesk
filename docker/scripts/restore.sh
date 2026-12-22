#!/usr/bin/env bash
set -euo pipefail

# PostgreSQL restore script with optional SHA-256 verification.
# Usage: DATABASE_URL=postgres://... ./docker/scripts/restore.sh <backup_file.dump>

BACKUP_FILE="${1:-}"

if [[ -z "${BACKUP_FILE}" || ! -f "${BACKUP_FILE}" ]]; then
    echo "ERROR: Provide an existing .dump backup file path." >&2
    exit 1
fi

if [[ -z "${DATABASE_URL:-}" ]]; then
    echo "ERROR: DATABASE_URL is required." >&2
    exit 1
fi

if [[ -f "${BACKUP_FILE}.sha256" ]]; then
    sha256sum --check "${BACKUP_FILE}.sha256"
fi

pg_restore --clean --if-exists --no-owner --no-privileges --dbname="${DATABASE_URL}" "${BACKUP_FILE}"
echo "Restore completed from: ${BACKUP_FILE}"
