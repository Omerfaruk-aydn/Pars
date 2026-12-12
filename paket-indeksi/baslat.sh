#!/usr/bin/env bash
# PARS Paket İndeksi - Yerel MVP başlatma (Docker gerektirmez)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

python -m pip install --quiet pypiserver
echo "PARS Paket İndeksi başlıyor: http://localhost:8080"
echo "Durdurmak için Ctrl+C"
python -m pypiserver run -p 8080 -P . -a . "$ROOT/paketler"
