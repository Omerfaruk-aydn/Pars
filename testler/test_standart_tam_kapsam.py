"""Tum genel standart kutuphane modulleri dinamik kopruden gecer mi?"""

import importlib.util
import sys

import pytest

HARIC = {
    'posix', 'pwd', 'grp', 'tty', 'termios', 'fcntl', 'resource', 'syslog',
    'nis', 'spwd', 'crypt', 'ossaudiodev', 'curses', 'readline', 'pty',
    'pipes', 'uu', 'xdrlib', 'aifc', 'audioop', 'chunk', 'cgi', 'cgitb',
    'imghdr', 'mailcap', 'msilib', 'nntplib', 'sndhdr', 'sunau', 'telnetlib',
    'antigravity', 'this', 'turtle', 'tkinter', 'idlelib', 'test',
    'lib2to3', 'ensurepip', 'venv', 'pydoc_data', 'msvcrt', 'winreg',
    'winsound', 'zoneinfo',
}

MODULLER = sorted(
    ad for ad in sys.stdlib_module_names
    if not ad.startswith('_') and ad not in HARIC
)


@pytest.mark.parametrize('ad', MODULLER)
def test_stdlib_modulu_kopruden_yuklenir(ad):
    try:
        mevcut = importlib.util.find_spec(ad) is not None
    except (ImportError, ValueError):
        mevcut = False
    if not mevcut:
        pytest.skip(f"{ad} bu platformda yok")
    from pars.cekirdek.dinamik_kopru import modul_al
    modul = modul_al(ad)
    assert modul is not None
    assert getattr(modul, '__name__', '') != ''
