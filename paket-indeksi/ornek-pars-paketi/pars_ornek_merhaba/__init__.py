"""PARS örnek merhaba paketi."""

__version__ = "0.1.0"


def selamla(isim: str = "Dünya") -> str:
    """Türkçe selamlama döndürür."""
    return f"Merhaba, {isim}! (PARS paket indeksinden)"
