"""Türkçe metot köprüsü testleri."""

import pytest

from pars.cekirdek.ceviri import cevir

METOTLAR = [
    ("l.ekle(1)", "l.append(1)"),
    ("l.uzat([2])", "l.extend([2])"),
    ("l.araya_ekle(0, 0)", "l.insert(0, 0)"),
    ("l.çıkar()", "l.pop()"),
    ("l.temizle()", "l.clear()"),
    ("l.sırala()", "l.sort()"),
    ("l.ters_çevir()", "l.reverse()"),
    ('m.böl(",")', 'm.split(",")'),
    ('"-".birleştir(x)', '"-".join(x)'),
    ("m.kırp()", "m.strip()"),
    ('m.değiştir("a", "b")', 'm.replace("a", "b")'),
    ("m.büyüt()", "m.upper()"),
    ("m.küçült()", "m.lower()"),
    ('m.başlıyor_mu("a")', 'm.startswith("a")'),
    ('m.bitiyor_mu("a")', 'm.endswith("a")'),
    ("d.anahtarlar()", "d.keys()"),
    ("d.değerler()", "d.values()"),
    ("d.öğeler()", "d.items()"),
    ('d.al("x")', 'd.get("x")'),
    ("f.satır_oku()", "f.readline()"),
    ("f.satırları_oku()", "f.readlines()"),
]


@pytest.mark.parametrize("pars_kodu,python_kodu", METOTLAR)
def test_metot_cevirisi(pars_kodu, python_kodu):
    assert cevir(pars_kodu) == python_kodu


def test_string_literal_korunur():
    assert cevir('x = "l.ekle(2)"') == 'x = "l.ekle(2)"'


def test_yorum_korunur():
    assert cevir("# l.ekle(2)") == "# l.ekle(2)"


def test_bilinmeyen_nitelik_korunur():
    assert cevir("nesne.özel(1)") == "nesne.özel(1)"


def test_noktasiz_ad_degismez():
    assert cevir("ekle(1)") == "ekle(1)"


def test_calisma_zamani():
    from pars.cekirdek.yurutucu import calistir
    assert calistir('l = [2, 1]\nl.sırala()\nyaz(l)') is True


def test_matematik_asal():
    from pars.standart import matematik
    assert matematik.asal_mi(97) is True
    assert matematik.asal_mi(8) is False


def test_rastgele_metin():
    from pars.standart import rastgele
    assert len(rastgele.rastgele_metin(8)) == 8


def test_liste_modulu():
    from pars.standart import liste
    assert liste is not None
