---
title: Paketler
description: parskur ve PARS Paket İndeksi ile paket yönetimi.
---

`parskur`, `pip`'in Türkçe arayüzüdür; paketleri yükler, kaldırır ve listeler.

## Yükleme

```bash
parskur yükle requests
parskur kaldır requests
parskur listele
parskur güncelle
```

## İndeks seçimi

Varsayılan olarak PARS Paket İndeksi ve PyPI birlikte kullanılır:

```bash
parskur yükle requests --indeks http://localhost:8080/simple/
parskur indeks
```

## Yayımlama

```bash
python -m build
parskur yayınla dist/*.whl
```

Depo adresi `PARS_INDEKS_URL` ortam değişkeninden veya `--indeks` ile verilir.

Paketlere ve yayımlama rehberine [Paketler](../../paketler/) bölümünden
ulaşabilirsin.
