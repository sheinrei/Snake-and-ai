
#!/bin/bash

set -e

cd "$(dirname "$0")/.." || exit 1

source back/venv/bin/activate

pip install -r back/requirements.txt

HOST="127.0.0.1"
PORT="5678"

uvicorn back.api:app \
    --host "$HOST" \
    --port "$PORT" \
    --reload \
    --log-level debug

echo "Serveur Uvicorn démarré sur http://$HOST:$PORT"
