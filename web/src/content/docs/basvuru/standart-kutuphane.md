---
title: Standart Kütüphane
description: PARS'ın 28 Türkçe standart modülü.
---

PARS, Türkçe adlarla 28 standart modül sunar:

`matematik`, `istatistik`, `metin`, `liste`, `koleksiyonlar`,
`yinelenebilirler`, `fonksiyonel`, `dosya`, `yol`, `zaman`, `takvim`,
`sistem`, `isletim`, `surec`, `iplik`, `gunluk`, `rastgele`, `sifreleme`,
`sikistirma`, `sayi`, `kopya`, `veri`, `veri_siniflari`, `ag`, `veritabani`,
`arguman`, `deneme`, `kopru`.

## Örnek

```pars
içe_aktar matematik
içe_aktar koleksiyonlar

yaz(matematik.asal_mi(97))
yaz(koleksiyonlar.en_sik("pars gibi pars"))
```

## Ayrıntılı liste

Her modülün fonksiyonları için depodaki
[`dokuman/STANDART_KUTUPHANE.md`](https://github.com/mrcbrbn5361/Pars/blob/main/dokuman/STANDART_KUTUPHANE.md)
dosyasına bak.
