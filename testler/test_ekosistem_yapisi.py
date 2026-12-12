"""
Ekosistem yapısı testleri
-------------------------
Ağ erişimi gerektirmeyen, hızlı yapısal kontroller.
"""

import json
from pathlib import Path

PROJE_KOKU = Path(__file__).resolve().parent.parent

OTOMASYON_DIZINI = PROJE_KOKU / 'pars_otomasyon'
PAKET_INDEKSI = PROJE_KOKU / 'paket-indeksi'
VSCODE_UZANTISI = PROJE_KOKU / 'vscode-uzantisi'

BEKLENEN_SNIPPET_ONEKLERI = {'fonksiyon', 'eğer', 'için', 'sınıf', 'dene'}


def _json_oku(yol: Path):
    return json.loads(yol.read_text(encoding='utf-8'))


def test_otomasyon_pars_dosyalari_mevcut_ve_dolu():
    dosyalar = sorted(OTOMASYON_DIZINI.glob('*.pars'))
    assert dosyalar, 'pars_otomasyon içinde .pars dosyası bulunamadı'
    for dosya in dosyalar:
        icerik = dosya.read_text(encoding='utf-8').strip()
        assert icerik, f'{dosya.name} boş'


def test_paket_indeksi_temel_dosyalar():
    beklenen = [
        PAKET_INDEKSI / 'baslat.ps1',
        PAKET_INDEKSI / 'baslat.sh',
        PAKET_INDEKSI / 'docker-compose.yml',
        PAKET_INDEKSI / 'ornek-pars-paketi' / 'pyproject.toml',
    ]
    for yol in beklenen:
        assert yol.is_file(), f'Eksik dosya: {yol.relative_to(PROJE_KOKU)}'


def test_vscode_package_json_gecerli():
    veri = _json_oku(VSCODE_UZANTISI / 'package.json')
    assert veri['contributes']['languages']


def test_vscode_snippet_dosyasi_gecerli_ve_onekler_tam():
    veri = _json_oku(VSCODE_UZANTISI / 'snippets' / 'pars.json')
    onekler = {parca['prefix'] for parca in veri.values()}
    assert BEKLENEN_SNIPPET_ONEKLERI <= onekler


def test_vscode_snippet_katkisi_dogru_yolu_gosteriyor():
    paket = _json_oku(VSCODE_UZANTISI / 'package.json')
    dil = paket['contributes']['languages'][0]['id']
    katkilar = paket['contributes']['snippets']
    assert katkilar, 'package.json içinde snippet katkısı yok'
    for katki in katkilar:
        assert katki['language'] == dil
        hedef = (VSCODE_UZANTISI / katki['path']).resolve()
        assert hedef.is_file(), f'Snippet yolu bulunamadı: {katki["path"]}'
        _json_oku(hedef)
