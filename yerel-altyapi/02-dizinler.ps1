# 2) D:\pars-depo dizin yapısını oluşturur (tamamı D diskinde).
$ErrorActionPreference = 'Stop'
$Kok = 'D:\pars-depo'

$dizinler = @(
    "$Kok\indeks\paketler",
    "$Kok\indeks\auth",
    "$Kok\onbellek\pip",
    "$Kok\onbellek\uv",
    "$Kok\onbellek\hf",
    "$Kok\onbellek\tmp",
    "$Kok\kayitlar"
)

foreach ($d in $dizinler) {
    New-Item -ItemType Directory -Force -Path $d | Out-Null
}

Write-Host "Dizin yapısı hazır: $Kok"
Get-ChildItem $Kok -Directory | ForEach-Object { "  $($_.FullName)" }
