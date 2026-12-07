# PARS Web Tasarım Rehberi

Bu belge, PARS resmî sitesinin tasarım yönünü tanımlar. Amacı
python.org / pypi.org seviyesinde **ciddi, güvenilir ve profesyonel** bir görünüm
yakalamak; ancak bunu PARS'ın kendi kimliğiyle, hiçbir görsel öğeyi birebir
kopyalamadan yapmaktır.

> Kapsam: `web/` (Astro + Starlight). Hedef: dokümantasyon + paket indeksi tek site.

---

## 1. Tasarım İlkeleri

1. **Kod önce.** Her ana bölümde çalıştırılabilir bir PARS örneği görünür.
2. **Türkçe ve sade.** Metin kısa, jargon az; Türkçe karakterler her yerde kusursuz.
3. **Sıcak ama ciddi.** Parlak amber vurgu, koyu lacivert taban; "oyuncak" değil.
4. **Hafif.** Varsayılan sıfır JS; animasyon yalnızca `prefers-reduced-motion` izin verirse.
5. **Erişilebilir.** WCAG 2.2 AA; klavye ile tam gezinme; anlamlı başlık hiyerarşisi.

## 2. Marka ve Renk Belirteçleri

Renkler mevcut PARS logosundan türetildi (koyu lacivert + amber).

| Belirteç | Değer | Kullanım |
| --- | --- | --- |
| `--pars-amber` | `#F3B134` | Birincil vurgu, CTA, aktif menü |
| `--pars-amber-koyu` | `#EF9F27` | Hover / basılı durum |
| `--pars-amber-acik` | `#F8C442` | Vurgu üstü metin, gradyan |
| `--pars-lacivert` | `#0F172A` | Metin, koyu zemin, footer |
| `--pars-lacivert-2` | `#1E293B` | İkincil yüzey (koyu mod) |
| `--pars-yuzey` | `#FFFFFF` | Ana zemin |
| `--pars-yuzey-sicak` | `#FFF9EE` | Vurgulu bölüm zemini |
| `--pars-cizgi` | `#E2E8F0` | Kenarlık, ayırıcı |
| `--pars-metin-soluk` | `#475569` | İkincil metin |
| `--pars-basari` | `#16A34A` | "Kuruldu" / yeşil durum |
| `--pars-hata` | `#DC2626` | Hata mesajı |

**Kural:** Amber yalnızca vurgu içindir; geniş alanlarda kullanılmaz (okunabilirlik).

## 3. Tipografi

| Rol | Font | Not |
| --- | --- | --- |
| Başlık | **IBM Plex Sans** (700/600) | Türkçe karakter desteği tam |
| Gövde | **IBM Plex Sans** (400/500) | 16–18 px, satır yüksekliği 1.6 |
| Kod | **JetBrains Mono** | 14–15 px, `font-variant-ligatures: none` |

Ölçek: `12 / 14 / 16 / 18 / 24 / 32 / 40 / 56 px`. Başlıklar için daha büyük
ekranlarda `clamp()` ile akıcı boyut.

## 4. Yerleşim

- İçerik genişliği: `1152px` (okuma sayfaları için `768px`).
- 12 sütunlu grid; boşluklar `8px` katları (8/16/24/32/48/64/96).
- Kırılma noktaları: `640px`, `768px`, `1024px`, `1280px`.
- Bölümler arası dikey boşluk: mobilde `48px`, masaüstünde `80–96px`.

## 5. Sayfa Anatomisi (python.org yapısından uyarlama)

### 5.1 Üst çubuk
İnce, koyu lacivert bir şerit (python.org'daki üst şeridin PARS karşılığı):

`PARS` · `Dokümanlar` · `Paketler` · `Topluluk` · `Haberler` · `GitHub ↗`

Sağda vurgulu CTA: **Projeyi destekle** (sponsorlar sayfasına gider).

### 5.2 Header / ana menü
- Solda PARS logosu (amber işaret + kelime işareti).
- Menü: **Başla** · **Dokümanlar** · **Paketler** · **Topluluk** · **Hakkında**
- Mobilde açılır menü; aktif sayfa amber alt çizgi ile işaretlenir.

### 5.3 Hero
- H1: `Pars gibi hızlı. Türkçe gibi güzel.`
- Alt metin: 1–2 cümle (ne olduğu + kimin için).
- Eylemler: **Hemen başla** (birincil) · **GitHub'da gör** (ikincil).
- Sağda (mobilde altta) **canlı kod bloğu**: kopyalanabilir PARS örneği ve
  `pip install pars-turkce-dil` kurulum kutusu.

### 5.4 Özellik bölümleri (dönüşümlü)
python.org'un "Functions Defined / All the Flow You'd Expect" düzeninden
esinlenen, ama özgün:

1. **Türkçe sözdizimi** — kod solda, açıklama sağda.
2. **Python ekosistemi** — kod sağda, açıklama solda.
3. **Paketler** — `parskur` örneği + paket indeksi bağlantısı.

Her blok: küçük etiket (`DİL` / `Ekosistem` / `Paketler`), başlık, 2–3 satır,
"Daha fazla →" bağlantısı.

### 5.5 Hızlı kartlar
Dört kutu (python.org'daki Get Started / Download / Docs / Jobs karşılığı):

| Kart | İçerik |
| --- | --- |
| **Başla** | Kurulum + ilk program |
| **İndir** | `pip install pars-turkce-dil` |
| **Dokümanlar** | Dil referansı, standart kütüphane |
| **Paketler** | Paket ara / yayımla |

### 5.6 Haberler ve değişiklik günlüğü
- Sol: son sürüm notları (1.0.2, 1.0.1…).
- Sağ: topluluk haberleri / etkinlikler.

### 5.7 "PARS ile neler yapılır?"
python.org'un "Use Python for…" bölümünün uyarlaması: web, veri, otomasyon,
eğitim başlıkları altında PARS örnekleri.

### 5.8 Footer
Dört sütun (python.org footer yapısı):
1. **Dil** — Dokümanlar, Referans, Örnekler, Standart kütüphane
2. **Paketler** — Arama, Yayımlama, İndeks durumu
3. **Topluluk** — Katkı rehberi, Davranış kuralları, GitHub
4. **Proje** — Hakkında, Lisans (MIT), Destek, İletişim

Alt satır: `© PARS Topluluğu · MIT Lisansı` + "Bu site Astro ile üretildi".

## 6. Site Haritası

```
/                       Ana sayfa (pazarlama + özet)
/baslangic/             Kurulum ve ilk program
/referans/              Dil referansı
/paketler/              Paket indeksi (listeleme + arama)
/paketler/<ad>/         Paket detayı (PyPI proje sayfası uyarlaması)
/yayinla/               Paket yayımlama rehberi
/topluluk/              Katkı, davranış kuralları, sponsorluk
/haberler/              Değişiklik günlüğü + haberler
/hakkinda/              Proje ve lisans
/simple/                PEP 503 makine indeksi (menüde gizli)
```

## 7. Paket İndeksi Sayfaları (pypi.org uyarlaması)

### 7.1 `/paketler/`
- Büyük arama kutusu.
- Paket kartı: ad, sürüm, kısa açıklama, `pip install <ad>` kopyalama,
  etiketler, güncelleme tarihi.
- Boş durum: "Henüz paket yok. İlkini sen yayımla."

### 7.2 `/paketler/<ad>/`
PyPI proje sayfası yapısı:
- Başlık + sürüm etiketi.
- Kurulum komutu (kopyala düğmesi).
- README (paket metadata'sından üretilir).
- Sağ kenar: yazar, lisans, bağlantılar, yayın geçmişi.
- "Depodan kur" ve "Kaynağı gör" eylemleri.

### 7.3 `/yayinla/`
- 3 adım: derle → doğrula → yükle (`parskur yayınla`).
- `parskur` komut çıktısı örneği.
- İlk yayın için kontrol listesi.

## 8. Bileşen Kütüphanesi

| Bileşen | Açıklama |
| --- | --- |
| `Hero` | Başlık + CTA + kod bloğu |
| `KodOrnegi` | Dile göre renklendirme, kopyala, çalıştır (ileride) |
| `KurulumKutusu` | `pip install ...` + kopyala |
| `OzellikBolumu` | Dönüşümlü metin/kod |
| `HizliKart` | İkon + başlık + açıklama + ok |
| `HaberListesi` | Tarih + başlık + etiket |
| `PaketKarti` | Ad, sürüm, açıklama, kurulum |
| `SponsorSeridi` | Sponsor logoları (şimdilik "yeriniz hazır" kartı) |
| `Cagri` | Sayfa sonu "Katkı sağla / sponsor ol" |

## 9. Erişilebilirlik

- Kontrast: metin/zemin en az 4.5:1 (amber üstünde koyu metin).
- Tüm etkileşimler klavye ile; görünür `:focus-visible` halkası.
- `lang="tr"`, anlamlı `alt`, başlıklarda atlama yok.
- Renk tek başına anlam taşımaz (durum ikon + metinle).

## 10. Hareket

- Geçişler `150–250ms ease-out`; sayfa geçiş animasyonu yok.
- Hover: kart yükseklik `2px` + gölge.
- `prefers-reduced-motion: reduce` → tüm hareketler kapalı.

## 11. Uygulama Planı (Astro/Starlight)

1. **Faz 1 (temel):** Starlight teması üzerine özel `custom.css`; renk ve tipografi belirteçleri; logo ve favicon.
2. **Faz 2 (ana sayfa):** splash şablonu + `Hero`, `HizliKart`, `OzellikBolumu`.
3. **Faz 3 (paketler):** statik JSON'dan üretilen `/paketler/` listesi ve detay sayfaları.
4. **Faz 4 (indeks):** `/simple/` PEP 503 HTML üretimi + GitHub Releases bağlantıları.
5. **Faz 5 (topluluk):** haberler, sponsorluk, katkı sayfaları.

## 12. Neyi Kopyalamıyoruz

- Python logosu, yılan görseli, PSF renkleri ve sayfa düzeni birebir alınmaz.
- PyPI'nin turuncu/gri kimliği taklit edilmez.
- Metinler ve örnekler PARS'a özgü yazılır.
- İlham yalnızca **bilgi mimarisi** düzeyindedir: neyin nerede olduğu, kullanıcı
  akışı ve içerik hiyerarşisi.

## 13. Başarı Ölçütleri

- İlk ziyarette "bu ciddi bir dil projesi" hissi (hero + kurulum + doküman).
- Paket yükleme veya yayımlama en fazla 2 tıklama uzaklıkta.
- Mobilde ilk anlamlı boyama < 2.5 s, sayfa ağırlığı < 300 KB.
- Lighthouse erişilebilirlik ≥ 95.
