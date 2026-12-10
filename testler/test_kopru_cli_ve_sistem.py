"""Köprü CLI ve sistem modülü kapsam testleri."""

import os
import sys

import pytest

from pars.cli import kopru as kopru_cli
from pars.standart import sistem


class TestKopruCli:
    @pytest.fixture
    def sahte_kopru(self, monkeypatch):
        durum = {'ozellik': {'status_code': 'durum_kodu', 'json': 'json',
                             'get': 'al'},
                 'hata': None}

        def ozellik_listesi(ad):
            if durum['hata']:
                raise RuntimeError(durum['hata'])
            return durum['ozellik']

        monkeypatch.setattr(kopru_cli._kopru, 'ozellik_listesi', ozellik_listesi)
        return durum

    def test_yaz_ozellikler(self, sahte_kopru, capsys):
        assert kopru_cli._yaz_ozellikler('requests') == 0
        cikti = capsys.readouterr().out
        assert 'requests' in cikti
        assert 'durum_kodu' in cikti
        assert 'json' in cikti

    def test_yaz_ozellikler_hata(self, sahte_kopru, capsys):
        sahte_kopru['hata'] = 'modül yok'
        assert kopru_cli._yaz_ozellikler('yok') == 1
        assert 'Köprü hatası' in capsys.readouterr().err

    def test_ara(self, sahte_kopru, capsys):
        assert kopru_cli._ara('requests', 'durum') == 0
        assert 'durum_kodu' in capsys.readouterr().out
        assert kopru_cli._ara('requests', 'zzz') == 1
        sahte_kopru['hata'] = 'x'
        assert kopru_cli._ara('requests', 'x') == 1

    def test_disa(self, monkeypatch, capsys):
        monkeypatch.setattr(kopru_cli._kopru, 'disa_aktar',
                            lambda ad, hedef, takma: 'kopru.pars')
        assert kopru_cli._disa('requests') == 0
        assert 'kopru.pars' in capsys.readouterr().out
        monkeypatch.setattr(kopru_cli._kopru, 'disa_aktar',
                            lambda *a: (_ for _ in ()).throw(RuntimeError('x')))
        assert kopru_cli._disa('requests') == 1

    def test_dogrula(self, monkeypatch, capsys):
        monkeypatch.setattr(kopru_cli._kopru, '_dogrula', lambda ad: {
            'basarili': True, 'ad': 'requests', 'surum': '2.0',
            'ozellik_sayisi': 10})
        assert kopru_cli._dogrula('requests') == 0
        assert '2.0' in capsys.readouterr().out

        monkeypatch.setattr(kopru_cli._kopru, '_dogrula', lambda ad: {
            'basarili': True, 'ad': 'x', 'surum': None, 'ozellik_sayisi': 1})
        assert kopru_cli._dogrula('x') == 0
        assert 'bilinmiyor' in capsys.readouterr().out

        monkeypatch.setattr(kopru_cli._kopru, '_dogrula', lambda ad: {
            'basarili': False, 'hata': 'kurulu değil'})
        assert kopru_cli._dogrula('x') == 1

    def test_main(self, sahte_kopru, monkeypatch, capsys):
        assert kopru_cli.main([]) == 0
        assert 'Kullanım' in capsys.readouterr().out
        assert kopru_cli.main(['-h']) == 0

        assert kopru_cli.main(['ara', 'requests']) == 1
        assert kopru_cli.main(['ara', 'requests', 'durum']) == 0

        assert kopru_cli.main(['dışa']) == 1
        monkeypatch.setattr(kopru_cli, '_disa',
                            lambda ad, hedef, takma: 0)
        assert kopru_cli.main(['dışa', 'requests', '-o', 'x.pars', '--ad', 'istek']) == 0

        assert kopru_cli.main(['doğrula']) == 1
        monkeypatch.setattr(kopru_cli, '_dogrula', lambda ad: 0)
        assert kopru_cli.main(['doğrula', 'requests']) == 0

        assert kopru_cli.main(['requests']) == 0


class TestSistem:
    def test_ortam_degiskeni(self):
        sistem.ortam_degiskeni_ata('PARS_TEST_DEGISKEN', 'deger')
        assert sistem.ortam_degiskeni('PARS_TEST_DEGISKEN') == 'deger'
        assert sistem.ortam_degiskeni('PARS_YOK_DEGISKEN', 'varsayilan') == 'varsayilan'
        os.environ.pop('PARS_TEST_DEGISKEN', None)

    def test_dizin_islemleri(self, tmp_path):
        eski = sistem.calisma_dizini()
        try:
            sistem.dizin_degistir(str(tmp_path))
            assert sistem.calisma_dizini() == str(tmp_path)
        finally:
            os.chdir(eski)

    def test_komut_calistir(self):
        komut = f'"{sys.executable}" -c "print(42)"'
        cikti, hata, kod = sistem.komut_calistir(komut)
        assert '42' in cikti
        assert kod == 0

    def test_islem_bilgileri(self):
        assert sistem.islem_id() > 0
        assert isinstance(sistem.argumanlar(), list)
        assert sistem.cpu_sayisi() >= 1
        assert sistem.ev_dizini()
        assert sistem.kullanici_adi()
        assert sistem.isletim_sistemi()
        assert sistem.platform_bilgisi()
        assert sistem.python_surumu()
        assert sistem.pars_surumu()
        with pytest.raises(SystemExit) as hata:
            sistem.islem_sonlandir(3)
        assert hata.value.code == 3

    def test_bellek_kullanimi(self):
        bilgi = sistem.bellek_kullanimi()
        assert set(bilgi) == {'toplam', 'kullanilan', 'yuzde'}
