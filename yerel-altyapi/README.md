# PARS Yerel Altyapı (WSL + Paket Deposu)

Amaç: PARS paket indeksini ve `parskur` entegrasyonunu tamamen **D diskinde**
çalıştırmak. Bu klasördeki betikler sırayla uygulanır.

## Disk yerleşimi

| Ne | Nerede |
| --- | --- |
| Ubuntu dağıtım diski (VHDX) | `D:\WSL-Ubuntu\ext4.vhdx` |
| Swap / çökme dökümleri | `D:\WSL-Ubuntu\swap.vhdx`, `D:\pars-depo\kayitlar\wsl-crash` |
| Paket deposu verisi | `D:\pars-depo\indeks` |
| pip / uv / HF önbellekleri | `D:\pars-depo\onbellek` |
| Linux içi venv ve servis | VHDX içinde (`/opt/pars-depo/venv`) → fiziksel olarak D'de |

> Not: WSL'nin kendisi (wsl.exe, çekirdek) bir Windows bileşenidir ve Windows
> tarafından C'ye kurulur; bu değiştirilemez. Dağıtım diski, swap ve tüm proje
> verisi D'de tutulur. `%UserProfile%\.wslconfig` küçük bir yapılandırma
> dosyasıdır ve D'deki swap/döküm konumlarını belirtmek için gereklidir.

## Adımlar

Her komut `D:\Pars` içinden çalıştırılır.

```powershell
# 0) Dizin yapısı
.\yerel-altyapi\02-dizinler.ps1

# 1) Ubuntu'yu D:\WSL-Ubuntu'ya kur + iç kurulum + servis
.\yerel-altyapi\01-wsl-kur.ps1

# 2) Servis durumu (HTTP kontrolü dahil)
.\yerel-altyapi\03-depo-servis.ps1 durum

# 3) Örnek paketi derle, depoya yükle, depodan kur
.\yerel-altyapi\04-ornek-paket.ps1

# 4) parskur entegrasyonunu dene
.\yerel-altyapi\05-parskur-dene.ps1
```

Oturum ortamı (indeks adresi, önbellekler):

```powershell
. .\yerel-altyapi\ortam.ps1            # sadece bu oturum
.\yerel-altyapi\ortam.ps1 -Kalici      # kullanıcı ortamına kalıcı yaz
```

## Servis komutları

```powershell
.\yerel-altyapi\03-depo-servis.ps1 baslat
.\yerel-altyapi\03-depo-servis.ps1 durdur
.\yerel-altyapi\03-depo-servis.ps1 yeniden-baslat
```

Depo adresi: <http://localhost:8080/simple/> (WSL içinde 8080, Windows'tan
`localhost:8080` ile erişilir).

## parskur komutları

```bash
parskur indeks                    # etkin indeks ayarlarını göster
parskur yükle <paket>              # PARS_INDEKS_URL kullanılır
parskur yükle <paket> --indeks http://localhost:8080/simple/
parskur yayınla dist/*.whl         # depoya yükle (twine)
```

Ortam değişkenleri: `PARS_INDEKS_URL`, `PARS_INDEKS_EK_URL`,
`PARS_DEPO_KULLANICI`, `PARS_DEPO_SIFRE`.
