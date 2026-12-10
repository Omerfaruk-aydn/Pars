---
title: Kurulum
description: PARS'ı pip veya parskur ile kur.
---

## Gereksinimler

- Python 3.10 veya üzeri
- Windows, Linux veya macOS

## pip ile kurulum

```bash
pip install pars-turkce-dil
```

## parskur ile kurulum

`parskur`, pip'in Türkçe arayüzüdür:

```bash
parskur yükle pars-turkce-dil
```

Yerel PARS Paket İndeksi'nden kurmak için:

```bash
parskur yükle pars-turkce-dil --indeks http://localhost:8080/simple/
```

## Kurulumu doğrula

```bash
pars --surum
```

Sürüm numarası görünüyorsa hazırsın. Sonra [İlk Program](../../ogreticiler/ilk-program/) sayfasına
geç.
