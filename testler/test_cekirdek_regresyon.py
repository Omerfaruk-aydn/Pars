"""Çekirdek dil regresyon testleri.

Kapsam:
  a. Türkçe karakterli tanımlayıcılar (çeviri ve yürütme)
  b. AST ``.ekle()`` metot köprüsü (başarılı ekleme ve geçersiz hedef)
  c. ``dinamik_kopru`` hata yolları (Türkçe, anlaşılır hata mesajları)

Testler hızlıdır ve ağ erişimi kullanmaz.
"""

import ast

import pytest

from pars.cekirdek import dinamik_kopru, metot_koprusu
from pars.cekirdek.ceviri import cevir
from pars.cekirdek.yurutucu import calistir


class TestTurkceTanimlayicilar:
    """ş, ğ, ü, ö, ç, ı, İ içeren adlar korunmalı ve çalışmalı."""

    TANIMLAYICILAR = [
        'şeker', 'ağaç', 'üzüm', 'ölçü', 'çiçek', 'ırmak', 'İstanbul',
    ]

    def test_ceviride_korunur(self):
        kod = '\n'.join(
            f'{ad} = {i}' for i, ad in enumerate(self.TANIMLAYICILAR)
        )
        python_kodu = cevir(kod)
        for ad in self.TANIMLAYICILAR:
            assert ad in python_kodu
        # Üretilen kod geçerli Python olmalı.
        ast.parse(python_kodu)

    def test_degiskenler_calisir(self):
        kod = (
            'şeker = 10\n'
            'ağaç = 5\n'
            'üzüm = 3\n'
            'ölçü = 2\n'
            'çiçek = 4\n'
            'ırmak = 1\n'
            'İstanbul = 7\n'
            'iddia şeker + ağaç + üzüm + ölçü + çiçek + ırmak + İstanbul == 32\n'
        )
        assert calistir(kod) is True

    def test_metin_degeri_calisir(self):
        kod = "şehir = 'İstanbul'\niddia şehir == 'İstanbul'\n"
        assert calistir(kod) is True

    def test_fonksiyon_adi_calisir(self):
        kod = (
            'fonksiyon hesapla(ölçü, ışık):\n'
            '    döndür ölçü * ışık\n'
            'iddia hesapla(3, 4) == 12\n'
        )
        assert calistir(kod) is True


class TestEkleKoprusu:
    """``.ekle()`` köprüsü: pars/cekirdek/metot_koprusu.py."""

    def test_ast_donusumu(self):
        agac = metot_koprusu.uygula('l = [1]\nl.ekle(2)')
        kod = ast.unparse(agac)
        assert '__pars_metot__' in kod
        assert "'ekle'" in kod
        assert "'append'" in kod

    def test_basarili_ekleme_calisir(self):
        kod = 'l = [1, 2]\nl.ekle(3)\niddia l == [1, 2, 3]\n'
        assert calistir(kod) is True

    def test_ozel_sinif_metodu_once_gelir(self):
        kod = (
            'sınıf Kutu:\n'
            '    fonksiyon ekle(öz, x):\n'
            '        öz.x = x\n'
            '        döndür öz.x\n'
            'k = Kutu()\n'
            'iddia k.ekle(5) == 5\n'
        )
        assert calistir(kod) is True

    def test_gecersiz_hedef_hata_verir(self):
        with pytest.raises(AttributeError):
            metot_koprusu.calistir(5, 'ekle', 'append')

    def test_gecersiz_hedef_cokme_yerine_hata_doner(self, capsys):
        assert calistir('x = 5\nx.ekle(1)') is False
        hata = capsys.readouterr().err
        assert 'Nitelik Hatası' in hata


class TestDinamikKopruHataYollari:
    """Hatalı kullanım Türkçe ve anlaşılır hata üretmeli, çökmemeli."""

    def test_olmayan_modul_turkce_hata(self):
        ad = 'kesinlikle_olmayan_modul_abc123'
        with pytest.raises(ModuleNotFoundError) as hata:
            dinamik_kopru.modul_al(ad)
        mesaj = str(hata.value)
        assert 'bulunamadı' in mesaj
        assert ad in mesaj

    def test_olmayan_nitelik_turkce_hata(self):
        vekil = dinamik_kopru.modul_al('textwrap')
        with pytest.raises(AttributeError) as hata:
            vekil.boyle_bir_nitelik_yok_xyz
        mesaj = str(hata.value)
        assert 'bulunamadı' in mesaj
        assert 'boyle_bir_nitelik_yok_xyz' in mesaj

    def test_olmayan_metot_cagrisi_cokmez(self):
        vekil = dinamik_kopru.modul_al('textwrap')
        with pytest.raises(AttributeError):
            vekil.olmayan_fonksiyon_xyz()

    def test_turkce_ve_ingilizce_adlar_calisir(self):
        vekil = dinamik_kopru.modul_al('textwrap')
        metin = 'uzun bir metin'
        assert vekil.sar(metin, 8) == vekil.wrap(metin, 8)
