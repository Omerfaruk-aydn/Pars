"""Karmasik sayilar - cmath Turkce sarmalayicisi."""
import cmath

__all__ = ['karmasik_kok', 'faz_acisi', 'kutupsal', 'dikdortgensel']


def karmasik_kok(x):
    """Karmasik karekok."""
    return cmath.sqrt(x)


def faz_acisi(x):
    """Faz acisi (radyan)."""
    return cmath.phase(x)


def kutupsal(x):
    """Kutupsal (mutlak deger, aci)."""
    return cmath.polar(x)


def dikdortgensel(mutlak, aci):
    """Kutupsaldan dikdortgen forma."""
    return cmath.rect(mutlak, aci)
