# Uygun Komutlar (Türkçe ve PARS uyumlu)

Bu liste `D:\Pars` projesindeki mevcut komut yüzeyinin "tamamen Türkçe ve PARS uyumlu" kabul edilen kısmını gösterir.
Kaynak: `pyproject.toml`, `setup.py`, `pars/cli/komutlar.py`, `pars/cli/paket.py`, `pars/cli/kopru.py`, `README.md`.

## 1) Giriş noktaları (uygun)
| Komut | Durum | Not |
|---|---|---|
| `pars` | Uygun | Ana PARS komutu. |
| `parskur` | Uygun | Türkçe paket yöneticisi adı. |
| `parskopru` | Uygun | Türkçe köprü komutu adı. |

## 2) `pars` alt komutları / kullanımlar (uygun)
| Komut | Durum | Not |
|---|---|---|
| `pars <dosya.pars>` | Uygun | `.pars` ana kaynak uzantısı. |
| `pars <dosya.kolay>` | Uygun | Kolay PARS dosyası çalıştırma. |
| `pars derle <dosya.pars>` | Uygun | Türkçe komut. |
| `pars yeni <proje_adı>` | Uygun | Türkçe komut. |
| `pars çalıştır <komut>` | Uygun | Türkçe komut. |
| `pars calistir <komut>` | Uygun | ASCII Türkçe karşılık (uyumluluk). |
| `pars kontrol <dosya.pars>` | Uygun | Türkçe komut. |
| `pars -kontrol <dosya.pars>` | Uygun | Türkçe bayrak/komut. |
| `pars cevir <dosya.pars>` | Uygun | Türkçe komut (ASCII). |
| `pars çevir <dosya.pars>` | Uygun | Türkçe komut. |
| `pars -cevir <dosya.pars>` | Uygun | Türkçe bayrak/komut. |
| `pars köprü ...` | Uygun | Türkçe komut. |
| `pars kopru ...` | Uygun | ASCII Türkçe karşılık. |
| `pars --sürüm` | Uygun | Türkçe bayrak. |
| `pars --surum` | Uygun | ASCII Türkçe karşılık. |
| `pars --yardım` | Uygun | Türkçe bayrak. |
| `pars --yardim` | Uygun | ASCII Türkçe karşılık. |
| `pars yardım` | Uygun | Türkçe komut. |
| `pars yardim` | Uygun | ASCII Türkçe karşılık. |
| `pars --giriş` | Uygun | Türkçe bayrak. |
| `pars --giris` | Uygun | ASCII Türkçe karşılık. |

## 3) `parskur` alt komutları (uygun)
| Komut | Durum | Not |
|---|---|---|
| `parskur yükle <paket>` | Uygun | Türkçe. |
| `parskur yukle <paket>` | Uygun | ASCII Türkçe karşılık. |
| `parskur kur <paket>` | Uygun | Türkçe. |
| `parskur kaldır <paket>` | Uygun | Türkçe. |
| `parskur kaldir <paket>` | Uygun | ASCII Türkçe karşılık. |
| `parskur sil <paket>` | Uygun | Türkçe. |
| `parskur güncelle <paket>` | Uygun | Türkçe. |
| `parskur guncelle <paket>` | Uygun | ASCII Türkçe karşılık. |
| `parskur yenile <paket>` | Uygun | Türkçe. |
| `parskur listele` | Uygun | Türkçe. |
| `parskur liste` | Uygun | Türkçe. |
| `parskur göster <paket>` | Uygun | Türkçe. |
| `parskur goster <paket>` | Uygun | ASCII Türkçe karşılık. |
| `parskur bilgi <paket>` | Uygun | Türkçe. |
| `parskur dışa [dosya]` | Uygun | Türkçe. |
| `parskur disa [dosya]` | Uygun | ASCII Türkçe karşılık. |
| `parskur dondur [dosya]` | Uygun | Türkçe. |
| `parskur içe <dosya>` | Uygun | Türkçe. |
| `parskur ice <dosya>` | Uygun | ASCII Türkçe karşılık. |
| `parskur ara <terim>` | Uygun | Türkçe. |

## 4) `pars köprü` / `parskopru` alt komutları (uygun)
| Komut | Durum | Not |
|---|---|---|
| `pars köprü <modül>` | Uygun | Türkçe. |
| `pars köprü ara <modül> <terim>` | Uygun | Türkçe. |
| `pars köprü dışa <modül> [-o yol]` | Uygun | Türkçe. |
| `pars köprü disa <modül>` | Uygun | ASCII Türkçe karşılık. |
| `pars köprü doğrula <modül>` | Uygun | Türkçe. |
| `pars köprü dogrula <modül>` | Uygun | ASCII Türkçe karşılık. |
| `--yardım/--yardim` (köprü yardım) | Uygun | Türkçe. |

## 5) Not
- "Uygun" = Türkçe veya ASCII-Türkçe karşılığı olan, PARS kimliğiyle uyumlu yüzey.
- Aynı işlevin İngilizce takma adı varsa o takma ad "uygun olmayan" listesine alınmıştır (geri uyumluluk için kodda kalabilir, ama birincil yüzey olmamalı).
