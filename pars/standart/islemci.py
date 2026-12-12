"""Islemci modulu - operator Turkce sarmalayicisi."""
import operator as _o

__all__ = ['topla', 'cikar', 'carp', 'bol', 'esit_mi', 'kucuk_mu', 'buyuk_mu', 'oge_al', 'nitelik_al']
topla = _o.add
cikar = _o.sub
carp = _o.mul
bol = _o.truediv
esit_mi = _o.eq
kucuk_mu = _o.lt
buyuk_mu = _o.gt
oge_al = _o.getitem
nitelik_al = _o.attrgetter
