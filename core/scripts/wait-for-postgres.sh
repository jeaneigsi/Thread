#!/bin/sh
set -eu

python - <<'PY'
import os
import sys
import time
from urllib.parse import urlparse

database_url = os.environ.get("DATABASE_URL")
if not database_url:
    sys.exit(0)

parsed = urlparse(database_url)
host = parsed.hostname or "postgres"
port = parsed.port or 5432

for _ in range(60):
    try:
        import socket

        with socket.create_connection((host, port), timeout=2):
            sys.exit(0)
    except OSError:
        time.sleep(1)

raise SystemExit("PostgreSQL is not reachable.")
PY
