---
title: Paketler
---

PARS paketleri standart Python paketleme araçlarıyla (`whl` / `tar.gz`)
dağıtılır; yükleme ve yayımlama için `parskur` kullanılır.

## Paket yükleme

```bash
parskur yükle requests
```

Varsayılan olarak PARS Paket İndeksi ve PyPI birlikte kullanılır. Yerel bir
indekse yönlendirmek için:

```bash
parskur yükle requests --indeks http://localhost:8080/simple/
parskur indeks        # etkin indeks ayarlarını göster
```

## Paket yayımlama

```bash
python -m build
parskur yayınla dist/*.whl
```

Depo adresi `PARS_INDEKS_URL` ortam değişkeninden veya `--indeks` ile verilir.

## PARS Paket İndeksi

PARS Paket İndeksi, topluluğun kendi kütüphanelerini yayımlayıp
kurabileceği PyPI-benzeri bir depodur. İlk sürüm yerel geliştirme deposu
olarak çalışır; herkese açık indeks için altyapı desteği aranıyor.

- Yerel geliştirme: `D:\Pars\yerel-altyapi` (WSL + `pypiserver`)
- Örnek paket: `paket-indeksi/ornek-pars-paketi`
- Depo: <https://github.com/mrcbrbn5361/Pars>
