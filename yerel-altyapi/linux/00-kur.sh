#!/usr/bin/env bash
# PARS yerel altyapı - WSL (Ubuntu) iç kurulum.
# Root olarak çalıştırılır: wsl -d pars-ubuntu -u root --exec bash .../00-kur.sh
set -euo pipefail

export DEBIAN_FRONTEND=noninteractive
DEPO="/mnt/d/pars-depo"
VENV="/opt/pars-depo/venv"

echo "== 1/6 Temel paketler =="
apt-get update -y
apt-get install -y python3 python3-venv python3-pip ca-certificates

echo "== 2/6 'pars' kullanıcısı =="
if ! id pars >/dev/null 2>&1; then
    useradd -m -s /bin/bash pars
fi
echo 'pars ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/pars
chmod 440 /etc/sudoers.d/pars

echo "== 3/6 wsl.conf (systemd + varsayılan kullanıcı) =="
cat > /etc/wsl.conf <<'EOF'
[boot]
systemd=true

[user]
default=pars
EOF

echo "== 4/6 Veri dizinleri: $DEPO =="
mkdir -p "$DEPO/indeks/paketler" "$DEPO/indeks/auth" "$DEPO/kayitlar"
chown -R pars:pars "$DEPO" 2>/dev/null || true

echo "== 5/6 Python sanal ortamı: $VENV =="
python3 -m venv "$VENV"
"$VENV/bin/pip" install --upgrade pip
"$VENV/bin/pip" install pypiserver

echo "== 6/6 systemd servisi: pars-depo =="
cat > /etc/systemd/system/pars-depo.service <<'EOF'
[Unit]
Description=PARS Paket Deposu (pypiserver)
After=network.target

[Service]
Type=simple
User=pars
Group=pars
ExecStart=/opt/pars-depo/venv/bin/pypi-server run -p 8080 -P . -a . /mnt/d/pars-depo/indeks/paketler
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable pars-depo.service

echo "Kurulum tamam. WSL yeniden başlatılınca servis 'systemctl start pars-depo' ile başlatılabilir."
