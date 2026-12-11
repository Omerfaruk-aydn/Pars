# Değişiklik Günlüğü

Bu dosya [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) biçimini ve
[Semantic Versioning](https://semver.org/lang/tr/) ilkelerini izler.
Sürüm politikası: [`dokuman/SURUM_POLITIKASI.md`](dokuman/SURUM_POLITIKASI.md)

## [1.0.3] - 2026-12-10

### Düzeltilen
- `.pars` içe aktarma kancası CLI başlangıcında ve `pars` paketi yüklenirken otomatik kurulur; paket içindeki kardeş `.pars` modülleri bulunur.
- `pars yeni --kutuphane` iskeletinde `__init__.py`, `.pars` yükleyicisini devreye sokar.
- Windows `cp1254` konsolunda `UnicodeEncodeError` yerine güvenli UTF-8 çıktı (`errors="replace"`).


### Eklenen
- Python 3.15 `tembel içe_aktar` (lazy import) sözdizimi desteği ve CI 3.15 matrisi.
- Web sitesinde kullanıcı odaklı `/hizli-baslangic/` sayfası ve Diátaxis URL mimarisi (`/ogreticiler/`, `/nasil-yapilir/`, `/basvuru/`, `/aciklamalar/`).
- Paket indeksi için `onaylandi` etiketiyle tetiklenen otomatik manifest PR otomasyonu.
- 460 birim test ve %81 test kapsamı.
- Türkçe metot takma adları köprüsü (`.ekle`, `.böl`, `.kırp`, `.anahtarlar` vb.).

### Eklenen
- `pars yeni <ad> --kutuphane`: yayınlanabilir PARS kütüphanesi iskeleti
  (`__init__.pars`, `pyproject.toml`, test, README).
- `parskur ara` artık ayarlı paket indeksinde arıyor (indeks yoksa yüklü
  paketlere geri düşer).
- Türkçe `match/case`: `eşleş` ve `kalıp` anahtar kelimeleri
  (varsayılan dal için `kalıp _`).
- 28 standart modül için duman testleri.
- GitHub Issues ve Discussions kanalları; hata/özellik şablonları.
- `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`.
- Sürüm politikası: [`dokuman/SURUM_POLITIKASI.md`](dokuman/SURUM_POLITIKASI.md).

### Değişen
- Sürüm artık tek kaynaktan (`pars/__init__.py`) okunuyor.
- PyPI yayını Trusted Publishing (OIDC) kullanıyor; API token'ı gerekmiyor.
- REPL banner ve hızlı başvuru metinleri Türkçe karakterlerle yazıldı.
- CI'da kapsam eşiği (%55) ve Python 3.14 testleri.

### Düzeltilen
- REPL'de `icin`/`eger` gibi ASCII yazımların birincil görünmesi.

### Planlanan
- Kalan 1.0.3 maddeleri: [`dokuman/SURUM_1.0.3_PLANI.md`](dokuman/SURUM_1.0.3_PLANI.md)

## [1.0.2] - 2026-12-07

### Eklenen
- `pars goster <dosya.pars>` komutu (`-p` uyumlu).
- `parskur` için yerel indeks desteği: `--indeks`, `--ek-indeks`,
  `parskur indeks`, `parskur yayınla`.

### Değişen
- Türkçe-birincil komut yüzeyi: `--giris`, `--surum`, `--yardim`.
- Paketleme metadata'sı tek kaynağa taşındı; SPDX lisans ifadesi.

### Düzeltilen
- Windows'ta metin dosyalarında varsayılan kodlama artık UTF-8.
- flake8 hataları (W504/E741/E302) ve CI uyumsuzlukları.

## [1.0.1] - 2026-12-07

### Eklenen
- `parskur`, `parspip`, `parspy`, `parskopru` komutları.
- `pars derle`, `pars köprü`, `.kolay` dosya desteği.
- `.pars` uzantısı (`.prs` uyumlu) ve `.pars` modül yükleme.
- Standart kütüphane 10 → 28 modül.

### Düzeltilen
- Niteliklerin yanlış çevrilmesi (`dosya.sil`), `süper()`, `dir()` çakışması.
- f-string içindeki Türkçe ifadeler, sayı ve string token'ları.

## [1.0.0] - 2026-12-07

### Eklenen
- İlk sürüm: Türkçe sözdizimi, Türkçe hata mesajları, REPL ve örnekler.
