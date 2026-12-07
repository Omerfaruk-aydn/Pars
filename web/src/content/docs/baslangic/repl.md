---
title: Etkileşimli Mod (REPL)
description: PARS'ı satır satır dene.
---

REPL, yazdığın her satırı anında çalıştırır:

```bash
pars -g
```

REPL içinde standart kütüphane hazır yüklüdür. Nokta ile başlayan komutlar:

| Komut | İşlev |
| --- | --- |
| `.yardim` | Komutları listeler |
| `.gecmis` | Önceki satırlar |
| `.sozdizimi` | Dil referansı |
| `.degiskenler` | Tanımlı değişkenler |

## Örnek

```pars
>>> yaz("merhaba")
merhaba
>>> toplam([1, 2, 3])
6
```

REPL'den çıkmak için `Ctrl+D` (Windows'ta `Ctrl+Z` + Enter) kullanılır.
