"""Kesir modulu - fractions Turkce sarmalayicisi."""
from fractions import Fraction

__all__ = ['Kesir', 'kesir_olustur']
Kesir = Fraction


def kesir_olustur(pay, payda):
    """Pay/payda ile kesir olustur."""
    return Fraction(pay, payda)
