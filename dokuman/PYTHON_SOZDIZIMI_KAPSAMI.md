# Python 3.0 → 3.15 Sözdizimi Kapsamı

Amaç: 3.0'dan 3.15'e kadar Python sözdizimsel yapılarının tamamını PARS
karşılıklarıyla belgelemek. **Taban 3.10, tavan 3.15 olarak sabit kalır**;
bu belge bir sürüm taahhüdü değil, kapsam envanteridir.

Durum işaretleri:
- ✅ doğal geçiş (Türkçe ad var, çalışıyor)
- 🔧 Türkçe ad var ama test yok
- ⏳ çalıştığın Python sürümüne bağlı
- ❓ araştırılacak / eksik

| Python | Sözdizimi yeniliği | PARS karşılığı | Durum |
| --- | --- | --- | --- |
| 3.0 | `print`, `exec` fonksiyon | `yaz()`, `çalıştır_kod()` | ✅ |
| 3.0 | `nonlocal` | `yerel_değil` | 🔧 |
| 3.0 | Sözlük kavrayışı, `{1,2}` küme | aynı | ✅ |
| 3.0 | `a, *b = ...` genişletilmiş açma | aynı | ✅ |
| 3.0 | Yalnızca anahtar sözcük argümanları | aynı | ✅ |
| 3.3 | `yield from` | `ver … den` | ❓ (`den` eşlemesi kontrol) |
| 3.5 | `async` / `await` | `eşzamansız` / `bekle` | ✅ |
| 3.5 | `@` matris çarpımı | aynı | ✅ |
| 3.5 | Tip ipuçları (`->`, `: int`) | aynı | ✅ |
| 3.6 | f-string | `f"..."` | ✅ |
| 3.6 | Değişken açıklaması `x: int` | aynı | ✅ |
| 3.6 | Sayıda `_` ayıracı | aynı | ✅ |
| 3.8 | Walrus `:=` | `:=` | ✅ |
| 3.8 | Yalnızca konumsal parametre `/` | `/` | 🔧 |
| 3.8 | f-string `=` hizalama | aynı | ⏳ |
| 3.9 | Esnek dekoratör sözdizimi | aynı | ✅ |
| 3.9 | Sözlük birleştirme `\|` | `\|` | ✅ |
| 3.10 | `match` / `case` | `eşleş` / `kalıp` | ✅ |
| 3.10 | Parantezli `with` | aynı | ✅ |
| 3.10 | `X \| Y` tip birleşimi | aynı | ✅ |
| 3.11 | `except*` (istisna grupları) | `hariç*` | ❓ (test yok) |
| 3.12 | Tip parametresi `def f[T]()` | `fonksiyon f[T]()` | ⏳ |
| 3.12 | `type` takma adı | `tip X = int` | ⏳ |
| 3.12 | f-string tırnak yeniden kullanımı | aynı | ⏳ |
| 3.13 | Tip parametresi varsayılanı `[T = int]` | aynı | ⏳ |
| 3.14 | Template string `t""` | `t"..."` (tokenizer desteği gerekli) | ❓ |
| 3.14 | Ertelenmiş açıklamalar | aynı | ⏳ |
| 3.14 | `except A, B:` (parantezsiz) | `hariç A, B:` | ⏳ |
| 3.15 | Tembel içe aktarma (lazy import) | `tembel içe_aktar modül` / `den_aktar modül tembel içe_aktar öge` | ✅ (çeviri; yürütme 3.15+) |

## Notlar

- ⏳ ile işaretli olanlar 3.10 tabanında doğal olarak yoktur; ilgili Python
  sürümünde çalıştırılınca kullanılabilir. PARS bunları yeniden tanımlamaz.
- ❓ ile işaretliler 1.0.3'te test edilip netleştirilecek.
- Bu iş bitene kadar sürüm numarası **1.0.3** kalır.
