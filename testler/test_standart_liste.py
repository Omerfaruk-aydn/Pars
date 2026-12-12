"""
Standart kütüphane — liste modülü testleri
"""

from collections import OrderedDict
import pytest
from pars.standart.liste import (
    duzlestir, tekil, grupla, dondur_liste,
    sirala_ters, filtrele, haritala,
    bolustur, ortak_elemanlar, fark, birlesim,
    anahtarlar, degerler, ciftler,
    sozluk_filtrele, sozluk_birlestir, tersle,
    yigin_olustur, yigina_ekle, yigindan_al,
    kuyruk_olustur, kuyruga_ekle, kuyruktan_al,
    zip_ile_birlestir, azalt, sozluk_harita, varsayilan_sozluk, sirali_sozluk,
    ilk, son, orta, pencere, parcala, sikistir, zip_uzun,
    karistir, ornek, indeks, sayim, kesisim,
    sozluk_anahtar_degistir, sozluk_derin_birlestir, liste_esitle,
)


class TestListeIslemleri:

    def test_duzlestir(self):
        assert duzlestir([[1, 2], [3, 4]]) == [1, 2, 3, 4]
        assert duzlestir([[1, [2, 3]], 4], 2) == [1, 2, 3, 4]

    def test_tekil(self):
        assert tekil([1, 2, 2, 3, 3, 3]) == [1, 2, 3]
        assert tekil(["a", "b", "a", "c"]) == ["a", "b", "c"]

    def test_grupla(self):
        assert grupla([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
        assert grupla([1, 2, 3], 1) == [[1], [2], [3]]

    def test_dondur_liste(self):
        assert dondur_liste([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
        assert dondur_liste([1, 2, 3], 0) == [1, 2, 3]

    def test_sirala_ters(self):
        assert sirala_ters([3, 1, 2]) == [3, 2, 1]

    def test_filtrele(self):
        assert filtrele(lambda x: x > 3, [1, 2, 3, 4, 5]) == [4, 5]

    def test_haritala(self):
        assert haritala(lambda x: x * 2, [1, 2, 3]) == [2, 4, 6]

    def test_bolustur(self):
        dogrular, yanlislar = bolustur([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert dogrular == [2, 4]
        assert yanlislar == [1, 3, 5]

    def test_ortak_elemanlar(self):
        assert ortak_elemanlar([1, 2, 3], [2, 3, 4]) == [2, 3]

    def test_fark(self):
        assert fark([1, 2, 3, 4], [2, 4]) == [1, 3]

    def test_birlesim(self):
        assert birlesim([1, 2], [3, 4]) == [1, 2, 3, 4]
        assert birlesim([1, 2], [2, 3]) == [1, 2, 3]


class TestSozlukIslemleri:

    def test_anahtarlar(self):
        assert anahtarlar({"a": 1, "b": 2}) == ["a", "b"]

    def test_degerler(self):
        assert degerler({"a": 1, "b": 2}) == [1, 2]

    def test_ciftler(self):
        assert ciftler({"a": 1}) == [("a", 1)]

    def test_sozluk_filtrele(self):
        sonuc = sozluk_filtrele({"a": 1, "b": 2, "c": 3}, lambda k, v: v > 1)
        assert sonuc == {"b": 2, "c": 3}

    def test_sozluk_birlestir(self):
        assert sozluk_birlestir({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_tersle(self):
        assert tersle({"a": 1, "b": 2}) == {1: "a", 2: "b"}


class TestYiginKuyruk:

    def test_yigin(self):
        yigin = yigin_olustur()
        yigina_ekle(yigin, 1)
        yigina_ekle(yigin, 2)
        yigina_ekle(yigin, 3)
        assert yigindan_al(yigin) == 3
        assert yigindan_al(yigin) == 2
        assert yigindan_al(yigin) == 1

    def test_yigin_bos(self):
        yigin = yigin_olustur()
        with pytest.raises(IndexError):
            yigindan_al(yigin)

    def test_kuyruk(self):
        kuyruk = kuyruk_olustur()
        kuyruga_ekle(kuyruk, 1)
        kuyruga_ekle(kuyruk, 2)
        kuyruga_ekle(kuyruk, 3)
        assert kuyruktan_al(kuyruk) == 1
        assert kuyruktan_al(kuyruk) == 2
        assert kuyruktan_al(kuyruk) == 3

    def test_kuyruk_bos(self):
        kuyruk = kuyruk_olustur()
        with pytest.raises(IndexError):
            kuyruktan_al(kuyruk)


class TestListeGenisletilmis:

    def test_dondur_liste_bos(self):
        assert dondur_liste([], 3) == []

    def test_zip_ile_birlestir(self):
        assert zip_ile_birlestir([1, 2], [3, 4]) == [(1, 3), (2, 4)]
        assert zip_ile_birlestir([1, 2, 3], [4]) == [(1, 4)]

    def test_azalt(self):
        assert azalt(lambda a, b: a + b, [1, 2, 3]) == 6
        assert azalt(lambda a, b: a + b, [1, 2, 3], 10) == 16

    def test_ortak_elemanlar_bos(self):
        assert ortak_elemanlar() == []

    def test_fark_bos(self):
        assert fark() == []

    def test_sozluk_harita(self):
        assert sozluk_harita({"a": 1, "b": 2}, lambda v: v * 10) == {"a": 10, "b": 20}

    def test_varsayilan_sozluk(self):
        d = varsayilan_sozluk(list)
        d["x"].append(1)
        assert d["x"] == [1]
        assert d["yeni"] == []

    def test_sirali_sozluk(self):
        d = sirali_sozluk()
        assert isinstance(d, OrderedDict)
        assert d == {}


class TestListeKisaYollar:

    def test_ilk(self):
        assert ilk([1, 2, 3]) == 1
        assert ilk([1, 2, 3], 2) == [1, 2]

    def test_son(self):
        assert son([1, 2, 3]) == 3
        assert son([1, 2, 3], 2) == [2, 3]

    def test_orta(self):
        assert orta([]) is None
        assert orta([1, 2, 3]) == 2
        assert orta([1, 2, 3, 4]) == [2, 3]

    def test_pencere(self):
        assert pencere([1, 2, 3, 4], 2) == [[1, 2], [2, 3], [3, 4]]
        assert pencere([1, 2], 0) == []
        assert pencere([1, 2], 3) == []

    def test_parcala(self):
        assert parcala([1, 2, 3, 4, 5], 2) == [[1, 2, 3], [4, 5]]
        assert parcala([1, 2, 3], 5) == [[1], [2], [3], [], []]
        assert parcala([1], 0) == []

    def test_sikistir(self):
        assert sikistir([1, 2], [3, 4]) == [(1, 3), (2, 4)]

    def test_zip_uzun(self):
        assert zip_uzun([1, 2], [3], dolgu=0) == [(1, 3), (2, 0)]

    def test_karistir_permutasyon(self):
        kaynak = [1, 2, 3, 4, 5]
        sonuc = karistir(kaynak)
        assert sorted(sonuc) == kaynak
        assert kaynak == [1, 2, 3, 4, 5]

    def test_ornek(self):
        sonuc = ornek([1, 2, 3, 4], 2)
        assert len(sonuc) == 2
        assert all(x in [1, 2, 3, 4] for x in sonuc)

    def test_indeks(self):
        assert indeks([10, 20, 30], 20) == 1
        assert indeks([10, 20], 99) == -1

    def test_sayim(self):
        assert sayim([1, 1, 2, 1], 1) == 3

    def test_kesisim(self):
        assert kesisim([1, 2, 3], [2, 3, 4]) == [2, 3]
        assert kesisim([1, 1, 2], [1]) == [1]
        assert kesisim() == []


class TestSozlukGenisletilmis:

    def test_sozluk_anahtar_degistir(self):
        assert sozluk_anahtar_degistir({"a": 1, "b": 2}, {"a": "x"}) == {"x": 1, "b": 2}

    def test_sozluk_derin_birlestir(self):
        a = {"k": {"x": 1}, "s": 1}
        b = {"k": {"y": 2}, "s": 2}
        assert sozluk_derin_birlestir(a, b) == {"k": {"x": 1, "y": 2}, "s": 2}
        assert a == {"k": {"x": 1}, "s": 1}

    def test_liste_esitle(self):
        assert liste_esitle([1, 2, 3], 2) == [1, 2]
        assert liste_esitle([1], 3, dolgu=0) == [1, 0, 0]
