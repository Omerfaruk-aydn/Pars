# PARS Paket İndeksi - Yerel MVP başlatma (Docker gerektirmez)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

python -m pip install --quiet pypiserver
Write-Host "PARS Paket İndeksi başlıyor: http://localhost:8080"
Write-Host "Durdurmak için Ctrl+C"
python -m pypiserver run -p 8080 -P . -a . (Join-Path $root "paketler")
