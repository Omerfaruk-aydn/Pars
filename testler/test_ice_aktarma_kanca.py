import sys
import importlib


def test_pars_kanca_ve_kardes_modul(tmp_path):
    paket = tmp_path / 'deneme_paket_x'
    paket.mkdir()
    (paket / '__init__.py').write_text('', encoding='utf-8')
    (paket / '__init__.pars').write_text(
        'içe_aktar kardes_x\nfonksiyon deger():\n    döndür kardes_x.sayi\n',
        encoding='utf-8')
    (paket / 'kardes_x.pars').write_text('sayi = 42\n', encoding='utf-8')

    from pars.cekirdek import ice_aktarma
    ice_aktarma.kur()
    ice_aktarma.yol_ekle(str(tmp_path))
    sys.path.insert(0, str(tmp_path))
    try:
        m = importlib.import_module('deneme_paket_x')
        assert m.deger() == 42
    finally:
        sys.path.remove(str(tmp_path))
        sys.modules.pop('deneme_paket_x', None)
        sys.modules.pop('kardes_x', None)


def test_turkce_karakterli_modul(tmp_path):
    (tmp_path / 'modül_türkçe.pars').write_text('değer = 7\n', encoding='utf-8')
    from pars.cekirdek import ice_aktarma
    ice_aktarma.kur()
    ice_aktarma.yol_ekle(str(tmp_path))
    sys.path.insert(0, str(tmp_path))
    try:
        m = importlib.import_module('modül_türkçe')
        assert m.değer == 7
    finally:
        sys.path.remove(str(tmp_path))
        sys.modules.pop('modül_türkçe', None)
