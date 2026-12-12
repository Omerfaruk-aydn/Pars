# 4) Örnek PARS paketini derler, yerel depoya yükler ve depodan kurup test eder.
. (Join-Path $PSScriptRoot 'ortam.ps1')

$ErrorActionPreference = 'Stop'
Bekle-ParsDepo
$Kok = 'D:\pars-depo'
$Paket = Join-Path $PSScriptRoot '..\paket-indeksi\ornek-pars-paketi'
$Hedef = Join-Path $Kok 'test'

Push-Location $Paket
try {
    Remove-Item -Recurse -Force dist, build -ErrorAction SilentlyContinue
    Get-ChildItem -Directory -Filter '*.egg-info' | Remove-Item -Recurse -Force

    python -m pip install --quiet build twine
    python -m build

    # Aynı sürümü yeniden yükleyebilmek için eski dosyaları temizle.
    Remove-Item "$Kok\indeks\paketler\pars_ornek_merhaba-*" `
        -Force -ErrorAction SilentlyContinue

    Push-Location (Join-Path $PSScriptRoot '..')
    try {
        Bekle-ParsDepo
        $dosyalar = Get-ChildItem (Join-Path $Paket 'dist') -File | ForEach-Object { $_.FullName }
        python -m pars.cli.paket yayınla @dosyalar
        if ($LASTEXITCODE -ne 0) { throw "Paket yayınlanamadı." }
    } finally { Pop-Location }

    Remove-Item -Recurse -Force $Hedef -ErrorAction SilentlyContinue
    $indeksHost = ([uri]$env:PARS_INDEKS_URL).Host
    python -m pip install --quiet --no-deps --target $Hedef --upgrade pars-ornek-merhaba `
        --index-url $env:PARS_INDEKS_URL --trusted-host $indeksHost
    if ($LASTEXITCODE -ne 0) { throw "Depodan kurulum başarısız." }

    $env:PYTHONPATH = $Hedef
    python -c "from pars_ornek_merhaba import selamla; print(selamla('PARS'))"
    Remove-Item Env:PYTHONPATH -ErrorAction SilentlyContinue
} finally {
    Pop-Location
}
