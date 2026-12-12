# pars_otomasyon

PARS diliyle yazılmış küçük otomasyon yardımcıları. Bu dizin hem `.pars`
kaynaklarını hem de PARS tarafından üretilen/çalıştırılan Python girişlerini
bir arada tutar.

## Betikler

| Dosya | Ne yapar |
| --- | --- |
| `__init__.pars` | Paket girişi. `selamla` fonksiyonunu tanımlar; `uzanti_ozeti_yaz` ve `adres_kontrol_et` fonksiyonlarını alt modüllere devreder. |
| `dosya_duzenle.pars` | `uzanti_ozeti_yaz(klasor_yolu, rapor_yolu="rapor.txt")`: Bir klasördeki dosyaları uzantılarına göre sayar ve özeti Türkçe bir rapor dosyasına yazar. |
| `durum_kontrol.pars` | `adres_kontrol_et(url, zaman_asimi=5)`: `requests` köprüsüyle bir adrese istek atar, HTTP durum kodunu ve "Çalışıyor / Yönlendirme / Uyarı / Hata" değerlendirmesini sözlük olarak döndürür. |

## Çalıştırma

Tek bir modülü çalıştırmak için:

```bash
pars pars_otomasyon/dosya_duzenle.pars
```

Paket olarak içe aktarmak için (başka bir `.pars` dosyasından):

```pars
içe_aktar pars_otomasyon

sonuc = pars_otomasyon.uzanti_ozeti_yaz("belgeler", "ozet.txt")
yaz(sonuc)
yaz(pars_otomasyon.selamla("PARS"))
```

`durum_kontrol.pars` çalışmak için `requests` kütüphanesine ihtiyaç duyar:

```bash
parskur yükle requests
pars pars_otomasyon/durum_kontrol.pars
```

## Notlar

- `dosya_duzenle.pars` yalnızca standart kütüphaneyi (`yol`, `zaman`) kullanır.
- `durum_kontrol.pars` ağ erişimi yapar; testler bu betiği ağa çıkmadan yalnızca
  varlık ve doluluk açısından doğrular.