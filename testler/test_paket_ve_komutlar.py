"""parskur (cli/paket) ve pars CLI (cli/komutlar) kapsam testleri."""

import sys

import pytest

from pars.cli import komutlar, paket


class TestPaket:
    def test_yukle_kaldir(self, monkeypatch, capsys):
        cagrilar = []
        monkeypatch.setattr(paket, '_pip_calistir',
                            lambda a: cagrilar.append(a) or 0)
        assert paket.paket_yukle() is False
        assert paket.paket_yukle('requests') is True
        assert paket.paket_yukle(gereksinim='r.txt', sessiz=True) is True
        assert cagrilar[0][0] == 'install'
        assert '--quiet' in cagrilar[1]
        assert '-r' in cagrilar[1]

        monkeypatch.setattr(paket, '_pip_calistir', lambda a: 1)
        assert paket.paket_yukle('x') is False

        assert paket.paket_kaldir() is False
        monkeypatch.setattr(paket, '_pip_calistir', lambda a: 0)
        assert paket.paket_kaldir('x') is True
        monkeypatch.setattr(paket, '_pip_calistir', lambda a: 1)
        assert paket.paket_kaldir('x') is False

    def test_guncelle_listele_goster(self, monkeypatch):
        cagrilar = []
        monkeypatch.setattr(paket, '_pip_calistir',
                            lambda a: cagrilar.append(a) or 0)
        assert paket.paket_guncelle() is True
        assert cagrilar[0] == ['install', '--upgrade', '--all']
        assert paket.paket_guncelle('x') is True
        assert paket.paket_listele() == 0
        assert paket.paket_listele(eski=True) == 0
        assert paket.paket_goster('x') == 0

    def test_disa_ve_ice(self, monkeypatch, tmp_path):
        monkeypatch.setattr(paket, '_pip_calistir', lambda a: 0)
        assert paket.paket_disa() == 0
        dosya = tmp_path / 'req.txt'
        assert paket.paket_disa(str(dosya)) == 0
        assert dosya.exists()
        assert paket.paket_ice(str(dosya)) is True

    def test_ara_yuklu_paketler(self, monkeypatch, capsys):
        class Sonuc:
            stdout = 'requests 2.0\nnumpy 1.0\n'

        monkeypatch.delenv('PARS_INDEKS_URL', raising=False)
        monkeypatch.setattr(paket.subprocess, 'run', lambda *a, **k: Sonuc())
        assert paket.paket_ara('req') == 0
        assert 'requests' in capsys.readouterr().out
        assert paket.paket_ara('zzz') == 0

    def test_indeks_bilgi(self, monkeypatch, capsys):
        monkeypatch.delenv('PARS_INDEKS_URL', raising=False)
        monkeypatch.delenv('PARS_INDEKS_EK_URL', raising=False)
        assert paket.paket_indeks_bilgi() == 0
        assert 'tanımlı değil' in capsys.readouterr().out

        class Yanit:
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def getcode(self):
                return 200

        monkeypatch.setenv('PARS_INDEKS_URL', 'https://ornek/simple/')
        monkeypatch.setattr(paket, 'urlopen', lambda *a, **k: Yanit())
        assert paket.paket_indeks_bilgi() == 0

    def test_yayinla(self, monkeypatch, tmp_path):
        monkeypatch.delenv('PARS_INDEKS_URL', raising=False)
        assert paket.paket_yayinla('x.whl') is False
        monkeypatch.setenv('PARS_INDEKS_URL', 'http://localhost:8080/simple/')
        assert paket.paket_yayinla() is False
        cagrilar = []
        monkeypatch.setattr(paket.subprocess, 'call',
                            lambda a: cagrilar.append(a) or 0)
        assert paket.paket_yayinla('x.whl') is True
        assert '--repository-url' in cagrilar[0]
        assert 'http://localhost:8080' in cagrilar[0]
        monkeypatch.setattr(paket.subprocess, 'call', lambda a: 1)
        assert paket.paket_yayinla('x.whl') is False

    def test_ayristirici_ve_main(self, monkeypatch):
        ay = paket._arguman_ayristirici()
        assert ay.parse_args(['göster', 'x']).paket == 'x'
        assert ay.parse_args(['ara', 'x']).terim == 'x'
        assert ay.parse_args(['yayınla', 'a.whl']).dosyalar == ['a.whl']

        monkeypatch.setattr(paket, 'paket_yukle', lambda *a, **k: True)
        assert paket.main(['yükle', 'x']) == 0
        monkeypatch.setattr(paket, 'paket_kaldir', lambda *a: True)
        assert paket.main(['kaldır', 'x']) == 0
        monkeypatch.setattr(paket, 'paket_guncelle', lambda *a, **k: True)
        assert paket.main(['güncelle']) == 0
        assert paket.main(['listele']) == 0
        monkeypatch.setattr(paket, 'paket_goster', lambda x: 0)
        monkeypatch.setattr(paket, 'paket_listele', lambda *a, **k: 0)
        monkeypatch.setattr(paket, 'paket_ara', lambda *a, **k: 0)
        assert paket.main(['göster', 'x']) == 0
        assert paket.main(['ara', 'x']) == 0
        assert paket.main([]) == 0


class TestKomutlar:
    def test_paket_adi(self):
        assert komutlar._paket_adi('Deneme Kütüphanesi') == 'deneme_kutuphanesi'
        assert komutlar._paket_adi('çğış') == 'cgis'
        assert komutlar._paket_adi('!!!') == 'pars_paketi'

    def test_yeni_proje(self, tmp_path, monkeypatch, capsys):
        monkeypatch.chdir(tmp_path)
        komutlar._yeni_proje_olustur('uygulama')
        kok = tmp_path / 'uygulama'
        assert (kok / 'ana.pars').exists()
        assert (kok / 'kutuphane.pars').exists()
        assert (kok / 'testler' / 'test_ana.pars').exists()
        assert (kok / 'gereksinimler.txt').exists()

    def test_yeni_kutuphane(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        komutlar._yeni_proje_olustur('Kütüphanem', kutuphane=True)
        kok = tmp_path / 'Kütüphanem'
        assert (kok / 'kutuphanem' / '__init__.pars').exists()
        assert (kok / 'pyproject.toml').exists()

    def test_yeni_var_olan_dizin(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        (tmp_path / 'var').mkdir()
        with pytest.raises(SystemExit):
            komutlar._yeni_proje_olustur('var')

    def test_main_cevir_kontrol_derle(self, tmp_path, capsys):
        dosya = tmp_path / 'a.pars'
        dosya.write_text('eğer x > 0:\n    yaz("p")\n', encoding='utf-8')
        assert komutlar.main(['-cevir', str(dosya)]) is None
        assert 'if x > 0:' in capsys.readouterr().out

        assert komutlar.main(['-kontrol', str(dosya)]) is None
        hatali = tmp_path / 'h.pars'
        hatali.write_text('eğer:\n', encoding='utf-8')
        with pytest.raises(SystemExit):
            komutlar.main(['-kontrol', str(hatali)])

        hedef = tmp_path / 'a.py'
        assert komutlar.main(['derle', str(dosya), '-o', str(hedef)]) is None
        assert hedef.exists()

    def test_main_goster(self, tmp_path, capsys):
        dosya = tmp_path / 'a.pars'
        dosya.write_text('yaz("p")\n', encoding='utf-8')
        assert komutlar.main(['goster', str(dosya)]) is None
        cikti = capsys.readouterr().out
        assert 'Uretilen Python Kodu' in cikti and 'yaz' in cikti

    def test_main_yeni_ve_hatali_kullanim(self, tmp_path, monkeypatch, capsys):
        monkeypatch.chdir(tmp_path)
        with pytest.raises(SystemExit):
            komutlar.main(['yeni'])
        assert komutlar.main(['yeni', 'p1']) is None
        assert (tmp_path / 'p1').exists()
        assert komutlar.main(['yeni', 'p2', '--kutuphane']) is None
        assert (tmp_path / 'p2' / 'p2' / '__init__.pars').exists()

    def test_main_kopru_ve_paket_yonlendirme(self, monkeypatch):
        cagrilar = []
        monkeypatch.setattr(
            komutlar.sys, 'exit', lambda k=0: cagrilar.append(('exit', k)))
        from pars.cli import kopru as kopru_cli
        from pars.cli import paket as paket_cli
        monkeypatch.setattr(kopru_cli, 'main', lambda a: cagrilar.append(('kopru', a)) or 0)
        monkeypatch.setattr(paket_cli, 'main', lambda a: cagrilar.append(('paket', a)) or 0)
        komutlar.main(['köprü', 'json'])
        komutlar.main(['paket', 'listele'])
        assert ('kopru', ['json']) in cagrilar
        assert ('paket', ['listele']) in cagrilar


    def test_main_surum_ve_yardim(self, capsys):
        assert komutlar.main(['--surum']) is None
        assert 'PARS v' in capsys.readouterr().out
        assert komutlar.main(['--yardim']) is None
