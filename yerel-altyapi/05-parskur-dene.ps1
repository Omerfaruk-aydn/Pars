# 5) parskur'un yerel depoyla entegrasyonunu dener (ayrı venv içinde).
. (Join-Path $PSScriptRoot 'ortam.ps1')

$ErrorActionPreference = 'Stop'
$Kok = 'D:\pars-depo'
$Venv = Join-Path $Kok 'venv'
$Python = Join-Path $Venv 'Scripts\python.exe'

if (-not (Test-Path $Python)) {
    python -m venv $Venv
    & $Python -m pip install --quiet --upgrade pip
    & $Python -m pip install --quiet -e 'D:\Pars'
}

Push-Location 'D:\Pars'
try {
    Bekle-ParsDepo
    Write-Host "`n== parskur indeks bilgisi =="
    & $Python -m pars.cli.paket indeks

    Write-Host "`n== parskur ile yerel depodan yükleme =="
    & $Python -m pars.cli.paket yükle pars-ornek-merhaba
    if ($LASTEXITCODE -ne 0) { throw "parskur yükleme başarısız." }

    Write-Host "`n== Kurulan paketi çalıştırma =="
    & $Python -c "from pars_ornek_merhaba import selamla; print(selamla('parskur'))"
} finally {
    Pop-Location
}
