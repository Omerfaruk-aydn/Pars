# PARS yerel altyapı ortam değişkenleri.
# Kullanım (oturumluk):  . .\yerel-altyapi\ortam.ps1
# Kalıcı (kullanıcı ortamı): .\yerel-altyapi\ortam.ps1 -Kalici
param([switch]$Kalici)

$Kok = 'D:\pars-depo'

function Get-WslIp {
    # WSL dağıtımının IPv4 adresini döndür (localhost yönlendirmesi gecikebildiği için).
    param([string]$Ad = 'pars-ubuntu')
    $cikti = (wsl -d $Ad --exec hostname -I 2>$null) -join ' '
    return ($cikti -split '\s+' |
        Where-Object { $_ -match '^\d+\.\d+\.\d+\.\d+$' } |
        Select-Object -First 1)
}

$wslIp = Get-WslIp
$indeksUrl = if ($wslIp) { "http://${wslIp}:8080/simple/" } else { 'http://localhost:8080/simple/' }

$ayarlar = [ordered]@{
    'PARS_DEPO_KOK'               = $Kok
    'PARS_INDEKS_URL'             = $indeksUrl
    'PARS_INDEKS_EK_URL'          = 'https://pypi.org/simple'
    'PARS_DEPO_KULLANICI'         = 'pars'
    'PARS_DEPO_SIFRE'             = 'pars'
    'PIP_CACHE_DIR'               = "$Kok\onbellek\pip"
    'UV_CACHE_DIR'                = "$Kok\onbellek\uv"
    'HF_HOME'                     = "$Kok\onbellek\hf"
    'VIRTUALENV_OVERRIDE_APP_DATA' = "$Kok\onbellek\virtualenv"
    'PIPENV_CACHE_DIR'            = "$Kok\onbellek\pipenv"
    'POETRY_CACHE_DIR'            = "$Kok\onbellek\poetry"
    'TMP'                         = "$Kok\onbellek\tmp"
    'TEMP'                        = "$Kok\onbellek\tmp"
}

foreach ($ad in $ayarlar.Keys) {
    $deger = $ayarlar[$ad]
    if ($Kalici) {
        [Environment]::SetEnvironmentVariable($ad, $deger, 'User')
    }
    Set-Item -Path "Env:$ad" -Value $deger
}

function Bekle-ParsDepo {
    # Servisi başlatır ve indeks HTTP yanıtı verene kadar bekler.
    param([int]$Saniye = 90)
    wsl -d pars-ubuntu -u root --exec systemctl start pars-depo 2>$null | Out-Null
    for ($i = 0; $i -lt $Saniye; $i++) {
        $ip = Get-WslIp
        if ($ip) {
            try {
                Invoke-WebRequest -Uri "http://${ip}:8080/simple/" `
                    -UseBasicParsing -TimeoutSec 2 | Out-Null
                $env:PARS_INDEKS_URL = "http://${ip}:8080/simple/"
                Write-Host "PARS paket deposu hazır: $env:PARS_INDEKS_URL"
                return $true
            } catch { }
        }
        Start-Sleep -Seconds 1
    }
    throw "PARS paket deposu $Saniye saniye içinde hazır olmadı."
}

Write-Host "PARS yerel altyapı ortamı yüklendi (depo: $Kok)."
Write-Host "İndeks: $env:PARS_INDEKS_URL"
if ($Kalici) { Write-Host "Değişkenler kalıcı olarak kullanıcı ortamına yazıldı." }
