"""Ondalik modulu - decimal Turkce sarmalayicisi."""
from decimal import Decimal, getcontext

__all__ = ['Ondalik', 'hassasiyet_ayarla']
Ondalik = Decimal


def hassasiyet_ayarla(basamak):
    """Ondalik hassasiyetini ayarla."""
    getcontext().prec = basamak
