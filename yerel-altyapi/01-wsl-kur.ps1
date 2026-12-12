# 1) Ubuntu'yu D diske kurar, .wslconfig'i D'ye yönlendirir ve iç kurulumu yapar.
# Tekrar çalıştırmak güvenlidir (idempotent).
param(
    [string]$Dagitim = 'Ubuntu-24.04',
    [string]$Ad = 'pars-ubuntu',
    [string]$Konum = 'D:\WSL-Ubuntu'
)

$ErrorActionPreference = 'Stop'
$Kok = 'D:\pars-depo'

function ConvertTo-WslPath([string]$Yol) {
    $surucu = $Yol.Substring(0, 1).ToLower()
    $kalan = $Yol.Substring(2).Replace('\', '/')
    return "/mnt/$surucu$kalan"
}

function Get-WslDagitimlar {
    $ham = (wsl -l -q 2>$null) -join "`n"
    $temiz = $ham -replace "`0", ''
    return @($temiz -split "`r?`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ })
}

New-Item -ItemType Directory -Force -Path $Kok, $Konum | Out-Null

# --- .wslconfig: swap ve çökme dökümleri de D'de kalsın ---
$wslconfig = Join-Path $env:USERPROFILE '.wslconfig'
if (-not (Test-Path $wslconfig)) {
    @"
[wsl2]
swapFile=D:\\WSL-Ubuntu\\swap.vhdx
crashDumpFolder=D:\\pars-depo\\kayitlar\\wsl-crash

[general]
distributionInstallPath=D:\\WSL-Ubuntu

[experimental]
sparseVhd=true
"@ | Set-Content -Path $wslconfig -Encoding ascii
    Write-Host ".wslconfig oluşturuldu: $wslconfig (swap/dökümler D'ye yönlendirildi)."
} else {
    Write-Host ".wslconfig zaten var, dokunulmadı: $wslconfig"
}

# --- Ubuntu dağıtımı ---
if ((Get-WslDagitimlar) -notcontains $Ad) {
    Write-Host "Ubuntu $Dagitim -> $Konum kuruluyor..."
    wsl --install $Dagitim --location $Konum --name $Ad --no-launch
    if ($LASTEXITCODE -ne 0) { throw "WSL kurulumu başarısız (kod $LASTEXITCODE)." }
} else {
    Write-Host "$Ad zaten kurulu."
}

# VHDX'i seyrek (sparse) yap: silinen alan diske geri döner.
wsl --manage $Ad --set-sparse true 2>$null | Out-Null

# --- Ubuntu içi kurulum ---
$betik = Join-Path $PSScriptRoot 'linux\00-kur.sh'
$wslBetik = ConvertTo-WslPath $betik
Write-Host "Ubuntu içi kurulum çalıştırılıyor: $wslBetik"
wsl -d $Ad -u root --exec bash $wslBetik
if ($LASTEXITCODE -ne 0) { throw "Ubuntu içi kurulum başarısız (kod $LASTEXITCODE)." }

# --- wsl.conf değişiklikleri için yeniden başlat ---
wsl --terminate $Ad 2>$null | Out-Null
Start-Sleep -Seconds 3
wsl -d $Ad -u root --exec systemctl start pars-depo
Write-Host "Hazır. Servis durumu için: .\yerel-altyapi\03-depo-servis.ps1 durum"
