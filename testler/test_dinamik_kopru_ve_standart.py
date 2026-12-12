"""Dinamik Türkçe köprü testleri."""

import base64
import urllib.parse


def test_yerel_modul_once():
    from pars.cekirdek.dinamik_kopru import modul_al
    assert hasattr(modul_al("matematik"), "asal_mi")


def test_textwrap_turkce_ve_ingilizce():
    from pars.cekirdek.dinamik_kopru import modul_al
    m = modul_al("textwrap")
    assert m.sar("uzun bir metin", 8) == m.wrap("uzun bir metin", 8)


def test_urllib_parse():
    from pars.cekirdek.dinamik_kopru import modul_al
    m = modul_al("urllib.parse")
    assert m.url_kodla({"a": "b c"}) == urllib.parse.urlencode({"a": "b c"})
    assert m.urlencode({"a": "1"}) == "a=1"


def test_base64():
    from pars.cekirdek.dinamik_kopru import modul_al
    m = modul_al("base64")
    assert m.b64_kodla(b"pars") == base64.b64encode(b"pars")
    assert m.b64encode(b"x") == base64.b64encode(b"x")


def test_uuid_ve_difflib():
    from pars.cekirdek.dinamik_kopru import modul_al
    assert str(modul_al("uuid").uuid4()) != ""
    d = modul_al("difflib")
    assert d.get_close_matches("abc", ["abc", "abd"]) == ['abc', 'abd']


def test_ad_cevirileri():
    from pars.cekirdek.dinamik_kopru import gercek_ad, turkce_ad
    assert turkce_ad("get_value") == "al_value"
    assert gercek_ad("al") == "get"
    assert gercek_ad("get") == "get"
