#!/usr/bin/env bash
set -euo pipefail

# PostgreSQL custom-format backup script with checksum and retention cleanup.
# Usage: DATABASE_URL=postgres://... ./docker/scripts/backup.sh [backup_dir]

BACKUP_DIR="${1:-./backups}"
RETENTION_DAYS="${RETENTION_DAYS:-14}"
TIMESTAMP="$(date -u +%Y%m%dT%H%M%SZ)"
OUT_FILE="${BACKUP_DIR}/ticketdesk_${TIMESTAMP}.dump"

if [[ -z "${DATABASE_URL:-}" ]]; then
    echo "ERROR: DATABASE_URL is required." >&2
    exit 1
fi

mkdir -p "${BACKUP_DIR}"
pg_dump --format=custom --no-owner --no-privileges --file="${OUT_FILE}" "${DATABASE_URL}"
sha256sum "${OUT_FILE}" > "${OUT_FILE}.sha256"

# Remove backups older than RETENTION_DAYS
find "${BACKUP_DIR}" -type f \( -name "ticketdesk_*.dump" -o -name "ticketdesk_*.dump.sha256" \) -mtime "+${RETENTION_DAYS}" -delete

echo "Backup created: ${OUT_FILE}"
