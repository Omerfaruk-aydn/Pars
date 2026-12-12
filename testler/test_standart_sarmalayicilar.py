"""Yeni standart kutuphane sarmalayicilari."""

import math


def test_kesir():
    from pars.standart import kesir
    assert kesir.kesir_olustur(1, 2) == kesir.Kesir(1, 2)


def test_ondalik():
    from pars.standart import ondalik
    assert ondalik.Ondalik("1.5") + ondalik.Ondalik("2.5") == ondalik.Ondalik("4.0")
    ondalik.hassasiyet_ayarla(10)


def test_karmasik():
    from pars.standart import karmasik
    assert karmasik.karmasik_kok(-1) == 1j
    assert math.isclose(karmasik.faz_acisi(1j), math.pi / 2)
    assert karmasik.dikdortgensel(1, 0) == 1 + 0j


def test_islemci():
    from pars.standart import islemci
    assert islemci.topla(2, 3) == 5
    assert islemci.oge_al([1, 2], 0) == 1
    assert islemci.nitelik_al("upper")("a")() == "A"


def test_ikili_arama():
    from pars.standart import ikili_arama
    liste = [1, 3, 5]
    assert ikili_arama.sol_indeks(liste, 3) == 1
    assert ikili_arama.sag_indeks(liste, 3) == 2
    ikili_arama.sola_ekle(liste, 2)
    assert liste == [1, 2, 3, 5]


def test_oncelikli_kuyruk():
    from pars.standart import oncelikli_kuyruk
    yigin = [3, 1, 2]
    oncelikli_kuyruk.yigina_donustur(yigin)
    assert oncelikli_kuyruk.yigindan_cikar(yigin) == 1
