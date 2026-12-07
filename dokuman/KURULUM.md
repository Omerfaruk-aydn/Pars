# Kurulum

## pip ile Kurulum

```bash
pip install pars-turkce-dil
```

## Kaynak Koddan Kurulum

```bash
git clone https://github.com/pars-lang/pars.git
cd pars
pip install -e .
```

## Geliştirme Kurulumu

```bash
pip install -e ".[dev]"
```

## Doğrulama

```bash
pars --surum
parskur --surum
```

Çıktı:

```
PARS v1.0.1
```

## İlk Program

```bash
echo 'yaz("Merhaba, Dünya!")' > merhaba.pars
pars merhaba.pars
```

Çıktı:

```
Merhaba, Dünya!
```

## Komutlar

```bash
pars merhaba.pars          # PARS çalıştır
pars --giris               # Etkileşimli konsol
parskur yükle requests     # Paket yükle
pars köprü json            # Python kütüphanesini PARS'a uyarla
pars dosya.py              # Python dosyasını çalıştır
```

> Geri uyumluluk: `parspip` (`parskur` takma adı) ve `parspy` çalışmaya devam eder.
