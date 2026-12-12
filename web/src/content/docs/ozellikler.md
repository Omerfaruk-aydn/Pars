---
title: Özellikler
description: PARS 1.0.3 temel yetenekleri.
---

PARS 1.0.3'ün temel yetenekleri.

## Türkçe sözdizimi ve metot köprüsü

Tüm anahtar kelimeler Türkçedir. Liste/metin/sözlük metotları Türkçe de çağrılabilir:

```pars
liste = [2, 1]
liste.sırala()
metin = "a,b".böl(",")
sozluk = {"a": 1}
yaz(sozluk.anahtarlar())
```

## Eşleştirme (`eşleş` / `kalıp`)

```pars
eşleş değer:
    kalıp 1:
        yaz("bir")
    kalıp _:
        yaz("başka")
```

## Üreteçler ve `verden`

```pars
fonksiyon sayılar():
    ver 1
    ver 2

fonksiyon kopyala(kaynak):
    verden kaynak
```

## Tembel içe aktarma (Python 3.15+)

```pars
tembel içe aktar matematik
```

## Python kütüphane köprüsü

```pars
içe_aktar köprü
istek = köprü.bagla("requests")
```

## Otomatik `.pars` import kancası

`modul.pars` ve `__init__.pars` içeren paketler doğrudan içe aktarılır:

```pars
içe_aktar benim_paketim
den_aktar benim_paketim içe_aktar fonksiyonum
```

## 28 standart modül

`matematik`, `metin`, `liste`, `dosya`, `zaman`, `ag`, `veritabani` ve daha fazlası.

## AST tabanlı `.ekle()` köprüsü

Türkçe metot adları tür farkındalıklı çalışır: yerleşik listelerde `[1, 2].ekle(3)` → `append`; kullanıcı sınıfında kendi `ekle` metodu varsa o çağrılır (`sınıf Kutu: fonksiyon ekle(...)`) — çakışma olmaz.

## Türkçe hata ipuçları

`SyntaxError`, `NameError`, `TypeError`, `AttributeError`, `FileNotFoundError` ve `ZeroDivisionError` için Türkçe açıklama ve ipucu satırları gösterilir.

