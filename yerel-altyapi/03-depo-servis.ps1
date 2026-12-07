# 3) PARS paket deposu servisini yönetir (WSL içinde systemd).
# Kullanım: .\03-depo-servis.ps1 baslat | durdur | durum | yeniden-baslat
param(
    [ValidateSet('baslat', 'durdur', 'durum', 'yeniden-baslat')]
    [string]$Islem = 'durum',
    [string]$Ad = 'pars-ubuntu'
)

$ErrorActionPreference = 'Stop'

if ($Islem -eq 'durum') {
    wsl -d $Ad -u root --exec systemctl status pars-depo --no-pager
    try {
        $yanit = Invoke-WebRequest -Uri 'http://localhost:8080/simple/' -UseBasicParsing -TimeoutSec 5
        Write-Host "HTTP kontrolü: erişilebilir (HTTP $($yanit.StatusCode))" -ForegroundColor Green
    } catch {
        Write-Host "HTTP kontrolü: erişilemiyor ($($_.Exception.Message))" -ForegroundColor Yellow
    }
    exit 0
}

$komut = @{
    'baslat'         = 'start'
    'durdur'         = 'stop'
    'yeniden-baslat' = 'restart'
}[$Islem]

wsl -d $Ad -u root --exec systemctl $komut pars-depo
Write-Host "Servis komutu uygulandı: $komut pars-depo"
