"""Oncelikli kuyruk - heapq Turkce sarmalayicisi."""
import heapq as _h

__all__ = ['yigina_ekle', 'yigindan_cikar', 'yigina_donustur', 'en_kucukler', 'en_buyukler']
yigina_ekle = _h.heappush
yigindan_cikar = _h.heappop
yigina_donustur = _h.heapify
en_kucukler = _h.nsmallest
en_buyukler = _h.nlargest
