---
title: İlk Program
description: İlk PARS programını yaz ve çalıştır.
---

## merhaba.pars

```pars
# merhaba.pars
yaz("Merhaba, Dünya!")

isim = girdial("Adın ne? ")
yaz(f"Hoş geldin, {isim}!")
```

Çalıştırmak için:

```bash
pars merhaba.pars
```

## Dosya uzantıları

- `.pars` — önerilen uzantı
- `.prs` — eski uzantı, geriye dönük uyumluluk için çalışır

## Python'a çevirip görmek

```bash
pars -cevir merhaba.pars
```

## Sözdizimi kontrolü

```bash
pars -kontrol merhaba.pars
```
