#!/bin/sh
# Tägliche Sicherung der russischen Spielerdaten auf den Hetzner-Server (nur 2 neueste Stände)
set -e
D=/root/backup_ru; mkdir -p $D
ssh -i /root/.ssh/ru_server -o BatchMode=yes root@177.177.219.65 'sqlite3 /srv/capy-api/data.db ".backup /tmp/ru_backup.db" && gzip -c /tmp/ru_backup.db && rm -f /tmp/ru_backup.db' > $D/data_$(date -u +%F).db.gz
ls -1t $D/data_*.db.gz | tail -n +3 | xargs -r rm -f   # Martin 22.12.2026: nur die 2 neuesten Stände
