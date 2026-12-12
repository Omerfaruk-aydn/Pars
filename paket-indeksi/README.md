# PARS Paket İndeksi (MVP)

PARS kullanıcılarının kendi kütüphanelerini yayımlayıp kurabileceği basit bir
PyPI-uyumlu paket indeksi ön çalışmasıdır.

Bu MVP, `pypiserver` ile çalışır ve standart `pip`/`twine`/`parskur` akışıyla
uyumludur.

## Hızlı başlangıç (Docker)

```bash
cd paket-indeksi
docker compose up -d
# İndeks: http://localhost:8080
```

## Hızlı başlangıç (Docker olmadan)

Windows:

```powershell
cd paket-indeksi
.\baslat.ps1
```

Linux/macOS:

```bash
cd paket-indeksi
./baslat.sh
```

## Örnek paketi derle ve yükle

Başka bir terminalde:

```bash
cd paket-indeksi/ornek-pars-paketi
python -m pip install --upgrade build twine
python -m build
python -m twine upload --repository-url http://localhost:8080 dist/*
# kullanıcı adı/şifre: boş bırakılabilir (MVP yerel mod)
```

## Paketi indeks üzerinden kur

```bash
python -m pip install --index-url http://localhost:8080/simple/ pars-ornek-merhaba
python -c "from pars_ornek_merhaba import selamla; print(selamla('PARS'))"
```

`parskur` pip tabanlı olduğu için aynı indeks `pip` yapılandırmasıyla kullanılabilir.

## Yayınlama akışı (sunucusuz)

1. Paketi derle: `python -m build`
2. Dosyaları bir GitHub Release'e yükle (asset olarak)
3. `web/src/data/paketler.json` manifestine ad, sürüm, dosya adresi ve
   `sha256` özetini ekle
4. `cd web; pnpm build` → `dist/simple/` (PEP 503) üretilir ve siteyle yayınlanır

Kullanıcı tarafı:

```bash
pip install --index-url https://mrcbrbn5361.github.io/Pars/simple/ pars-ornek-merhaba
```

Başvurular GitHub issue formu ile alınır:
`.github/ISSUE_TEMPLATE/paket-yayinla.yml`; alanlar
`.github/workflows/paket-dogrula.yml` ile otomatik doğrulanır.

## Notlar

- Bu bir **MVP**'dir; gerçek dağıtımda kimlik doğrulama, HTTPS, yedekleme ve
  alan adı (örn. `paket.parsdil.com`) eklenmelidir.
- Hedef üretim kurulumu: 1 VPS (2 vCPU / 4 GB RAM / 80 GB NVMe, Ubuntu 24.04)
  + reverse proxy (Caddy/Nginx) + HTTPS.
