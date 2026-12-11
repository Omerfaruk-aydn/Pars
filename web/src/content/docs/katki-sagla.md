---
title: Katkı Sağla
description: PARS'a katkı rehberi.
---

## Hata bildir

GitHub Issues üzerinden "Hata Bildirimi" şablonuyla:

- PARS sürümü (`pars --surum`)
- Yeniden üretme adımları
- Beklenen / gerçek davranış

Güvenlik açıkları için [SECURITY.md](https://github.com/mrcbrbn5361/Pars/blob/main/SECURITY.md).

## Geliştirme ortamı

```bash
git clone https://github.com/mrcbrbn5361/Pars.git
cd Pars
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

## Test

```bash
python -m pytest -q
python -m flake8 pars/ --max-line-length=100 --extend-ignore=E501,W503,E241
```

## Pull request

1. Değişikliği tek konuya odakla.
2. Test ekle veya mevcut testi güncelle.
3. `pytest` ve `flake8` temiz olsun.
4. `CHANGELOG.md`'ye not ekle.

Ayrıntılar: [CONTRIBUTING.md](https://github.com/mrcbrbn5361/Pars/blob/main/CONTRIBUTING.md)
