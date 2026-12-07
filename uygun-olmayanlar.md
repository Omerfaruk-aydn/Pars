# Uygun Olmayan Komutlar (Türkçe/PARS uyumu zayıf)

Bu liste "tamamen Türkçe ve PARS uyumlu" olmayan komut/yüzeyleri gösterir.
Hedef: uygun olanları bozmadan bunları Türkçeleştirmek veya birincil yüzeyden çekmek.

## 1) Giriş noktaları (uygun olmayan)
| Komut | Sorun | Önerilen güncelleme |
|---|---|---|
| `parspip` | Ad içinde İngilizce `pip` var. | Birincil adı `parskur` yap; `parspip` yalnızca geri uyumluluk takma adı kalabilir (dokümanda gösterme) veya sonraki majörde kaldır. |
| `parspy` | Ad içinde İngilizce `py` var. | Birincil adı Türkçe yap (örn. `parspython` değil; öneri: `parscal`/`parsuygula` gibi net Türkçe ad) veya `pars python` alt komutunu tamamen Türkçe karşılıkla değiştir. Geçişte eski ad geri uyumlu kalabilir. |

> Not: Giriş noktası adını kaldırmak kırıcı değişikliktir; 1.0.2'de "yeni Türkçe ad + eski ad uyumlu" stratejisi önerilir.

## 2) `pars` komut/flag takma adları (uygun olmayan)
| Komut/flag | Sorun | Önerilen güncelleme |
|---|---|---|
| `pars -g` | Türkçe değil (kısa/kriptik). | Birincil: `pars --giris/--giriş`; `-g` geri uyumlu kalsın ama belgelerden çıkar. |
| `pars --repl` | İngilizce. | Birincil Türkçe karşılık (`--etkilesim`/`--giris`); `--repl` geri uyumlu. |
| `pars -s` | Türkçe değil (kısa). | Birincil: `--surum/--sürüm`. |
| `pars --version` | İngilizce. | Birincil: `--surum/--sürüm`; `--version` geri uyumlu. |
| `pars -h` / `--help` | İngilizce. | Birincil: `--yardim/--yardım`; `-h/--help` geri uyumlu (argparse alışkanlığı) ama Türkçe birincil göster. |
| `pars -p <dosya>` | Kriptik, Türkçe değil. | Örn. `pars --python-goster` yerine Türkçe: `pars goster <dosya>` / `pars -pyg` gibi değil; net Türkçe bayrak belirle (`--pygoster`/`--cevir-calistir` kararı verilmeli). |
| `pars derle ... compile` (alias) | `compile` İngilizce. | Birincil `derle`; `compile` geri uyumlu ama belgede yok. |
| `pars yeni ... new` (alias) | `new` İngilizce. | Birincil `yeni`; `new` geri uyumlu. |
| `pars paket ...` | "paket" Türkçe ama pip/py PI anlamını belirsizleştiriyor. | PARS paket sistemi gelince `pars paket` = PARS paketi; Python/pip yolu ayrı ve açık Türkçe adla (`parskur`) kalsın. |
| `pars pip ...` / `pars parspip ...` yönlendirmesi | İngilizce adlar. | Sadece `parskur`/Türkçe ad belgelenmeli; eski yönlendirme sessiz uyumluluk olabilir. |
| `pars python ...` / `pars parspy ...` | İngilizce. | Türkçe birincil alt komut belirlenmeli. |
| `pars köprü ... bridge` (alias) | `bridge` İngilizce. | Birincil `köprü/kopru`; `bridge` geri uyumlu. |
| `pars <dosya.py>` / `parspy` yüzeyi | Python modu adı/konumu İngilizce. | Türkçe ad verilmeli (örn. `pars pythoncal` değil; tasarım kararı gerekli). |

## 3) `parskur` komut/flag takma adları (uygun olmayan)
| Komut/flag | Sorun | Önerilen güncelleme |
|---|---|---|
| `--version` | İngilizce. | Birincil `--surum/--sürüm`; `--version` geri uyumlu. |
| `search` (ara alias) | İngilizce. | Birincil `ara`; `search` geri uyumlu. |
| Argparse varsayılan `-h/--help` | İngilizce. | Türkçe yardım yüzeyi birincil; `-h/--help` uyumluluk. |
| Program kimliği `pip yerine` mesajlarında pip vurgusu | Gerekli ama yüzey İngilizce adı taşıyor. | "pip" yalnızca açıklama metninde kalabilir; komut adı/alias yüzeyi Türkçe olmalı. |

## 4) `pars köprü` / `parskopru` (uygun olmayan)
| Komut/flag | Sorun | Önerilen güncelleme |
|---|---|---|
| `search` (ara alias) | İngilizce. | Birincil `ara`. |
| `export` (dışa alias) | İngilizce. | Birincil `dışa/disa`. |
| `check` (doğrula alias) | İngilizce. | Birincil `doğrula/dogrula`. |
| `-h/--help` | İngilizce. | Birincil Türkçe yardım. |

## 5) `parspy` (uygun olmayan)
| Komut/flag | Sorun | Önerilen güncelleme |
|---|---|---|
| `parspy` komut adı | İngilizce `py`. | Türkçe birincil ad belirle (tasarım kararı). |
| `--version/-V` | İngilizce/kısa. | Birincil `--surum/--sürüm`. |
| `-h/--help` | İngilizce. | Türkçe yardım birincil. |
| `--modul/-m` yardım metni karışık | Kısmen karışık. | Türkçe açıklama/bayrak tutarlılığı. |
| Konsol/bant metinleri | Kısmen İngilizce terim (`Python ...`). | PARS kimliği korunarak Türkçe metinler. |

## 6) Dokümantasyon yüzeyi (uygun olmayan)
| Yüzey | Sorun | Önerilen güncelleme |
|---|---|---|
| `README.md` komut tablosu | `pip`, `python`, `search/export/check` gibi İngilizce adlar birincil gibi gösteriliyor. | Türkçe komutları birincil göster; İngilizce uyumluluk notunu küçük dipnot yap. |
| `pyproject.toml` / `setup.py` script adları | `parspip`, `parspy` birincil giriş noktası. | Türkçe birincil ad ekle; geçiş sürecinde eski adı koru. |

## Öncelik
1. **P0 (kırmadan):** Belgelerde İngilizce aliasları birincil göstermeyi bırak; Türkçeyi birincil yap.
2. **P1 (kırmadan):** Kodda Türkçe birincil ad/flag ekle, İngilizce aliasları gizli uyumluluk olarak tut.
3. **P2 (dikkat):** Giriş noktası yeniden adlandırma (`parspip/parspy`) — eski adı da bir süre koru, changelog’da deprecate et.
