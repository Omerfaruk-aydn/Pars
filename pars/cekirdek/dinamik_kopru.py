"""Otomatik dinamik Türkçe çeviri köprüsü.

Önce elle yazılmış Türkçe modülü (``pars.standart``) arar; yoksa Python
modülünü yükleyip Türkçe adları destekleyen bir vekile sarar. Orijinal
İngilizce adlar geriye dönük uyumluluk için korunur.
"""

import importlib

KELIME_ESLEME = {
    'get': 'al', 'read': 'oku', 'write': 'yaz', 'create': 'olustur',
    'delete': 'sil', 'load': 'yukle', 'dump': 'dok', 'encode': 'kodla',
    'decode': 'coz', 'parse': 'ayristir', 'check': 'kontrol_et',
    'find': 'bul', 'list': 'listele', 'path': 'yol', 'copy': 'kopyala',
    'move': 'tasi', 'open': 'ac', 'close': 'kapat', 'add': 'ekle',
    'remove': 'cikar', 'update': 'guncelle', 'items': 'ogeler',
    'keys': 'anahtarlar', 'values': 'degerler', 'split': 'bol',
    'join': 'birlestir', 'strip': 'kirp', 'replace': 'degistir',
    'upper': 'buyut', 'lower': 'kucult', 'startswith': 'basliyor_mu',
    'endswith': 'bitiyor_mu', 'format': 'bicimle', 'wrap': 'sar',
    'fill': 'doldur', 'dedent': 'girintiyi_kaldir', 'indent': 'girintile',
    'shorten': 'kisalt', 'quote': 'alintila', 'unquote': 'alintiyi_coz',
    'urlencode': 'url_kodla', 'urlparse': 'url_ayristir',
    'b64encode': 'b64_kodla', 'b64decode': 'b64_coz',
    'search': 'ara', 'match': 'esle', 'now': 'simdi', 'today': 'bugun',
    'sleep': 'bekle', 'run': 'calistir',
}

_TERS = {v: k for k, v in KELIME_ESLEME.items()}

_SARILMAYAN = (str, bytes, int, float, bool, complex, type(None),
               list, tuple, dict, set, frozenset)


def gercek_ad(ad: str) -> str:
    """Türkçe ya da İngilizce adı gerçek Python adına çevir."""
    if ad in KELIME_ESLEME:
        return ad
    return _TERS.get(ad, ad)


def turkce_ad(ad: str) -> str:
    """Python adını Türkçe karşılığına çevir (parça parça)."""
    parcalar = []
    for parca in ad.split('_'):
        parcalar.append(KELIME_ESLEME.get(parca, parca))
    return '_'.join(parcalar)


class TurkceNesneVekili:
    """Bir nesnenin metot ve özniteliklerine Türkçe adlarla erişim."""

    def __init__(self, nesne):
        object.__setattr__(self, '_nesne', nesne)

    def __getattr__(self, ad):
        hedef = gercek_ad(ad)
        nesne = object.__getattribute__(self, '_nesne')
        if not hasattr(nesne, hedef):
            hedef = ad
        try:
            deger = getattr(nesne, hedef)
        except AttributeError:
            raise AttributeError(
                f"'{ad}' bulunamadı: {type(nesne).__name__} nesnesinde "
                f"'{ad}' ya da '{gercek_ad(ad)}' niteliği yok"
            ) from None
        if callable(deger):
            def cagri(*args, **kwargs):
                return _sar(deger(*args, **kwargs))
            return cagri
        return _sar(deger)

    def __getitem__(self, anahtar):
        return _sar(object.__getattribute__(self, '_nesne')[anahtar])

    def __iter__(self):
        return iter(object.__getattribute__(self, '_nesne'))

    def __len__(self):
        return len(object.__getattribute__(self, '_nesne'))

    def __repr__(self):
        return repr(object.__getattribute__(self, '_nesne'))


def _sar(nesne):
    if isinstance(nesne, _SARILMAYAN):
        return nesne
    if hasattr(nesne, '__dict__') or hasattr(nesne, '__getattr__'):
        return TurkceNesneVekili(nesne)
    return nesne


class TurkceModulVekili(TurkceNesneVekili):
    """Bir Python modülünün Türkçe adlı vekili."""

    def __init__(self, modul):
        super().__init__(modul)
        object.__setattr__(self, '_ad', modul.__name__)

    def __repr__(self):
        return f'TurkceModulVekili({object.__getattribute__(self, "_ad")})'


def modul_al(ad: str):
    """Önce yerel Türkçe modülü, yoksa vekil sarılmış Python modülünü döndür."""
    try:
        return importlib.import_module('pars.standart.' + ad)
    except ImportError:
        pass
    try:
        return TurkceModulVekili(importlib.import_module(ad))
    except ImportError as hata:
        raise ModuleNotFoundError(
            f"'{ad}' modülü bulunamadı; kurulu olduğundan emin olun",
            name=ad,
        ) from hata
