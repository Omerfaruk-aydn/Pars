# Değişiklik Günlüğü

Bu dosya [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) biçimini ve
[Semantic Versioning](https://semver.org/lang/tr/) ilkelerini izler.
Sürüm politikası: [`dokuman/SURUM_POLITIKASI.md`](dokuman/SURUM_POLITIKASI.md)

## [Yayınlanmamış]

### Eklenecek
- 1.0.3 planındaki maddeler: [`dokuman/SURUM_1.0.3_PLANI.md`](dokuman/SURUM_1.0.3_PLANI.md)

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
