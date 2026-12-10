---
title: Komut Satırı
description: pars komutlarının tam listesi.
---

## Temel komutlar

```bash
pars dosya.pars          # çalıştır
pars -g                  # REPL
pars -cevir dosya.pars   # Python karşılığını göster
pars -kontrol dosya.pars # sözdizimi kontrolü
pars derle dosya.pars    # Python dosyasına derle
pars yeni projem         # yeni proje oluştur
```

## Takma adlar

```bash
pars --giris             # -g
pars --surum             # sürüm bilgisi
pars --yardim            # yardım
pars goster dosya.pars   # -p (çalıştır + Python kodunu göster)
```

## Kısa yollar

| Komut | Açıklama |
| --- | --- |
| `pars <dosya>` | Dosyayı çalıştırır |
| `pars -p <dosya>` | Çalıştırır ve Python kodunu gösterir |
| `pars köprü <modül>` | Python kütüphanesini PARS'a uyarlar |
| `pars çalıştır <komut>` | Sistem komutu çalıştırır |

Eski/İngilizce takma adlar (`--version`, `--help`, `--repl`, `parspy`,
`parspip`) geri uyumluluk için çalışmaya devam eder.
