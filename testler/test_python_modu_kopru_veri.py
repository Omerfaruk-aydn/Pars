"""python_modu, köprü ve veri modülleri için kapsam testleri."""

import sys

import pytest

from pars.cli import python_modu
from pars.standart import kopru, veri


class TestPythonModu:
    def test_kod_calistir(self, capsys):
        assert python_modu.kod_calistir('print("selam")') == 0
        assert 'selam' in capsys.readouterr().out

    def test_kod_calistir_systemexit_ve_hata(self):
        assert python_modu.kod_calistir('raise SystemExit(3)') == 3
        assert python_modu.kod_calistir('1/0') == 1

    def test_dosya_calistir(self, tmp_path):
        dosya = tmp_path / 'a.py'
        dosya.write_text(
            'import sys\nprint("arg:", sys.argv[1:])\n', encoding='utf-8')
        assert python_modu.dosya_calistir(str(dosya), ['x']) == 0
        assert sys.argv[0] != str(dosya)

    def test_dosya_calistir_hata_ve_systemexit(self, tmp_path):
        hata = tmp_path / 'h.py'
        hata.write_text('1/0', encoding='utf-8')
        assert python_modu.dosya_calistir(str(hata)) == 1
        cikis = tmp_path / 'c.py'
        cikis.write_text('raise SystemExit(2)', encoding='utf-8')
        assert python_modu.dosya_calistir(str(cikis)) == 2

    def test_modul_calistir(self, monkeypatch):
        cagri = {}
        monkeypatch.setattr(
            python_modu.runpy, 'run_module',
            lambda ad, **kw: cagri.update(ad=ad, kw=kw))
        assert python_modu.modul_calistir('mod', ['a']) == 0
        assert cagri['ad'] == 'mod'
        assert cagri['kw']['run_name'] == '__main__'

        def patla(ad, **kw):
            raise SystemExit(4)

        monkeypatch.setattr(python_modu.runpy, 'run_module', patla)
        assert python_modu.modul_calistir('mod') == 4

        def hata(ad, **kw):
            raise RuntimeError('x')

        monkeypatch.setattr(python_modu.runpy, 'run_module', hata)
        assert python_modu.modul_calistir('mod') == 1

    def test_konsol(self, monkeypatch):
        cagri = {}
        monkeypatch.setattr(python_modu.code, 'interact',
                            lambda **kw: cagri.update(kw))
        python_modu.konsol()
        assert cagri['banner'] == python_modu.BANNER

    def test_main_dallari(self, monkeypatch):
        cagrilar = []
        monkeypatch.setattr(python_modu, 'kod_calistir',
                            lambda k: cagrilar.append(('kod', k)) or 0)
        monkeypatch.setattr(python_modu, 'modul_calistir',
                            lambda m, a: cagrilar.append(('modul', m, a)) or 0)
        monkeypatch.setattr(python_modu, 'dosya_calistir',
                            lambda d, a: cagrilar.append(('dosya', d, a)) or 0)
        monkeypatch.setattr(python_modu, 'konsol',
                            lambda: cagrilar.append(('konsol',)))

        assert python_modu.main(['-c', 'x']) == 0
        assert python_modu.main(['-m', 'mod']) == 0
        assert python_modu.main(['d.py', 'a']) == 0
        assert python_modu.main([]) == 0
        assert cagrilar == [
            ('kod', 'x'), ('modul', 'mod', []), ('dosya', 'd.py', ['a']),
            ('konsol',)]

    def test_main_surum(self, capsys):
        with pytest.raises(SystemExit):
            python_modu.main(['--surum'])
        assert 'parspy' in capsys.readouterr().out


class TestKopru:
    def test_yeniden_disa_aktarimlar(self):
        assert callable(kopru.bagla)
        assert kopru.turkce_ad('status_code') == 'durum_kodu'
        assert kopru.ingilizce_ad('durum_kodu') == 'status_code'
        assert isinstance(kopru.ceviri_sozlugu(), dict)
        assert isinstance(kopru.ozellik_listesi('json'), dict)


class TestVeri:
    def test_json(self, tmp_path):
        metin = veri.json_metin({'a': 'ç'}, girintili=True)
        assert '\n' in metin and 'ç' in metin
        assert veri.json_cozumle(metin) == {'a': 'ç'}
        yol = tmp_path / 'v.json'
        veri.json_yaz(str(yol), {'x': 1})
        assert veri.json_oku(str(yol)) == {'x': 1}

    def test_json_hatasi(self):
        with pytest.raises(Exception):
            veri.json_cozumle('{bozuk')

    def test_csv(self, tmp_path):
        yol = tmp_path / 'v.csv'
        veri.csv_yaz(str(yol), [{'a': '1', 'b': '2'}, {'a': '3', 'b': '4'}])
        assert veri.csv_oku(str(yol)) == [
            {'a': '1', 'b': '2'}, {'a': '3', 'b': '4'}]
        # Boş liste hiçbir şey yazmaz
        bos = tmp_path / 'bos.csv'
        veri.csv_yaz(str(bos), [])
        assert not bos.exists()

    def test_pickle(self, tmp_path):
        yol = tmp_path / 'v.pkl'
        veri.kaydet({'a': [1, 2]}, str(yol))
        assert veri.yukle(str(yol)) == {'a': [1, 2]}

    def test_base64_ve_hash(self):
        kod = veri.base64_kodla(b'pars')
        assert veri.base64_coz(kod) == b'pars'
        assert len(veri.hash_hesapla('pars')) == 64
        assert len(veri.hash_hesapla('pars', 'md5')) == 32
