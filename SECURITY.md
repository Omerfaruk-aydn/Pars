# Güvenlik Politikası

## Desteklenen sürümler

| Sürüm | Güvenlik desteği |
| --- | --- |
| 1.0.x | ✅ |
| 0.x ve öncesi | ❌ |

## Açık bildirimi

Güvenlik açığını **herkese açık issue olarak açmayın**.

- E-posta: **miracbirben@gmail.com** (konu: `[GÜVENLİK] kısa açıklama`)
- Alternatif: GitHub üzerinden özel güvenlik raporu (Security → Report a vulnerability)

Lütfen şunları ekleyin:

1. Etkilenen sürüm ve bileşen (`pars`, `parskur`, web indeksi …)
2. Yeniden üretme adımları veya en küçük örnek
3. Beklenen ve gerçek davranış
4. Varsa önerdiğiniz düzeltme

## Süreç

- 48 saat içinde alındı bildirimi hedeflenir.
- 7 gün içinde ilk değerlendirme.
- Düzeltme yayınlandığında sürüm notlarında ve güvenlik duyurusunda
  bildirilir; isteğinize göre adınız anılır veya anonim kalır.

## Kapsam

- PARS yorumlayıcısı ve `pars` CLI
- `parskur` / `parspip` / `parspy` komutları
- PARS Paket İndeksi (manifest, statik `/simple`, başvuru doğrulama)

Ham Python yorumlayıcısı veya üçüncü taraf kütüphanelerden kaynaklanan sorunlar
ilgili projeye iletilmelidir.
