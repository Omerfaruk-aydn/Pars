"""Ikili arama - bisect Turkce sarmalayicisi."""
import bisect as _b

__all__ = ['sola_ekle', 'saga_ekle', 'sol_indeks', 'sag_indeks']
sola_ekle = _b.insort_left
saga_ekle = _b.insort_right
sol_indeks = _b.bisect_left
sag_indeks = _b.bisect_right
