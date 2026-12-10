"""REPL, ağ ve veritabanı modülleri için kapsam testleri."""

import io
import urllib.error

import pytest

from pars.standart import ag, veritabani


class SahteYanit:
    status = 200
    headers = {'Content-Type': 'application/json'}

    def __init__(self, govde=b'{"ok": true}'):
        self._govde = govde

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self._govde


class TestAg:
    def test_get(self, monkeypatch):
        istekler = []

        def sahte_urlopen(istek, timeout=None):
            istekler.append((istek, timeout))
            return SahteYanit(b'merhaba')

        monkeypatch.setattr(ag.urllib.request, 'urlopen', sahte_urlopen)
        sonuc = ag.get('https://ornek.test/x', basliklar={'X-Test': '1'},
                       zaman_asimi=5)
        assert sonuc == {
            'durum': 200,
            'basliklar': {'Content-Type': 'application/json'},
            'govde': 'merhaba',
        }
        istek, zaman = istekler[0]
        assert istek.get_method() == 'GET'
        assert istek.get_header('X-test') == '1'
        assert zaman == 5

    def test_get_http_hatasi(self, monkeypatch):
        def sahte_urlopen(istek, timeout=None):
            raise urllib.error.HTTPError(
                'https://ornek.test', 404, 'Yok', {},
                io.BytesIO(b'bulunamadi'))

        monkeypatch.setattr(ag.urllib.request, 'urlopen', sahte_urlopen)
        sonuc = ag.get('https://ornek.test')
        assert sonuc['durum'] == 404
        assert sonuc['govde'] == 'bulunamadi'

    def test_post_json(self, monkeypatch):
        yakalanan = {}

        def sahte_urlopen(istek, timeout=None):
            yakalanan['istek'] = istek
            return SahteYanit()

        monkeypatch.setattr(ag.urllib.request, 'urlopen', sahte_urlopen)
        ag.post('https://ornek.test', json_veri={'a': 1})
        istek = yakalanan['istek']
        assert istek.get_method() == 'POST'
        assert istek.data == b'{"a": 1}'
        assert istek.get_header('Content-type') == 'application/json'

    def test_post_form_bytes_ve_digeri(self, monkeypatch):
        veriler = []

        def sahte_urlopen(istek, timeout=None):
            veriler.append(istek.data)
            return SahteYanit()

        monkeypatch.setattr(ag.urllib.request, 'urlopen', sahte_urlopen)
        ag.post('https://ornek.test', veri={'a': 'b'})
        ag.post('https://ornek.test', veri=b'ham')
        ag.post('https://ornek.test', veri=123)
        assert veriler == [b'a=b', b'ham', b'123']

    def test_put_ve_sil(self, monkeypatch):
        yontemler = []

        def sahte_urlopen(istek, timeout=None):
            yontemler.append(istek.get_method())
            return SahteYanit()

        monkeypatch.setattr(ag.urllib.request, 'urlopen', sahte_urlopen)
        ag.put('https://ornek.test', json_veri={'a': 1})
        ag.put('https://ornek.test', veri='x')
        ag.sil_istek('https://ornek.test')
        assert yontemler == ['PUT', 'PUT', 'DELETE']

    def test_put_http_hatasi(self, monkeypatch):
        def sahte_urlopen(istek, timeout=None):
            raise urllib.error.HTTPError(
                'https://ornek.test', 500, 'Hata', {}, io.BytesIO(b'yok'))

        monkeypatch.setattr(ag.urllib.request, 'urlopen', sahte_urlopen)
        assert ag.put('https://ornek.test')['durum'] == 500
        assert ag.sil_istek('https://ornek.test')['durum'] == 500

    def test_yardimcilar(self, monkeypatch, tmp_path):
        indirilen = {}
        monkeypatch.setattr(
            ag.urllib.request, 'urlretrieve',
            lambda url, yol: indirilen.update(url=url, yol=yol))
        ag.dosya_indir('https://ornek.test/a', str(tmp_path / 'a'))
        assert indirilen['url'] == 'https://ornek.test/a'
        assert ag.url_kodla({'a': 'b c'}) == 'a=b+c'

    def test_json_al(self, monkeypatch):
        monkeypatch.setattr(ag, 'get', lambda url, basliklar=None: {
            'durum': 200, 'basliklar': {}, 'govde': '{"x": 5}'})
        assert ag.json_al('https://ornek.test') == {'x': 5}


class TestVeritabani:
    def test_temel_crud(self):
        with veritabani.Veritabani() as vt:
            vt.tablo_olustur('kisiler', {'ad': 'TEXT', 'yas': 'INTEGER'})
            kayit = vt.ekle('kisiler', {'ad': 'Ayşe', 'yas': 30})
            assert kayit == 1
            vt.ekle('kisiler', {'ad': 'Mehmet', 'yas': 25})

            assert len(vt.bul('kisiler')) == 2
            assert vt.bul('kisiler', 'yas > ?', (28,)) == [
                {'ad': 'Ayşe', 'yas': 30}]

            vt.guncelle('kisiler', {'yas': 31}, 'ad = ?', ('Ayşe',))
            assert vt.bul('kisiler', 'ad = ?', ('Ayşe',))[0]['yas'] == 31

            vt.sil('kisiler', 'ad = ?', ('Mehmet',))
            assert len(vt.bul('kisiler')) == 1

    def test_sorgu_ve_tablo_islemleri(self, tmp_path):
        dosya = tmp_path / 'test.db'
        vt = veritabani.Veritabani(str(dosya))
        vt.tablo_olustur('t', {'a': 'INTEGER'})
        assert 't' in vt.tablo_listele()
        vt.sorgu('INSERT INTO t (a) VALUES (?)', (7,))
        assert vt.sorgu('SELECT a FROM t') == [{'a': 7}]
        vt.tablo_sil('t')
        assert 't' not in vt.tablo_listele()
        vt.kapat()
        assert 'Veritabani' in repr(vt)

    def test_islem_geri_alma(self):
        vt = veritabani.Veritabani()
        vt.tablo_olustur('t', {'a': 'INTEGER'})
        # Not: ekle() kendi commit'ini yaptığı için işlem testi ham sorgu kullanır.
        vt.islem_baslat()
        vt.sorgu('INSERT INTO t (a) VALUES (?)', (1,))
        vt.islem_geri_al()
        assert vt.bul('t') == []
        vt.islem_baslat()
        vt.sorgu('INSERT INTO t (a) VALUES (?)', (2,))
        vt.islem_kaydet()
        assert vt.bul('t') == [{'a': 2}]
        vt.kapat()

    def test_hatali_sql(self):
        vt = veritabani.Veritabani()
        with pytest.raises(Exception):
            vt.sorgu('SELECT * FROM olmayan_tablo')
        vt.kapat()


class TestRepl:
    @staticmethod
    def _girdiler(monkeypatch, degerler):
        liste = list(degerler)

        def sahte_input(*args):
            if not liste:
                raise EOFError
            deger = liste.pop(0)
            if isinstance(deger, BaseException):
                raise deger
            return deger

        monkeypatch.setattr('builtins.input', sahte_input)

    def test_ifade_ve_ozel_komutlar(self, monkeypatch, capsys):
        from pars.cekirdek.repl import repl_baslat
        self._girdiler(monkeypatch, [
            '2 + 2', '.surum', '.gecmis', '.python',
            '.bilinmeyen', '.temiz', '.cikis',
        ])
        repl_baslat()
        cikti = capsys.readouterr().out
        assert '4' in cikti
        assert 'PARS v' in cikti
        assert '2 + 2' in cikti
        assert 'Bilinmeyen komut' in cikti

    def test_degiskenler_ve_yardim(self, monkeypatch, capsys):
        from pars.cekirdek.repl import repl_baslat
        self._girdiler(monkeypatch, ['x = 5', '.degiskenler', '.yardim', '.cikis'])
        repl_baslat()
        cikti = capsys.readouterr().out
        assert 'x = 5' in cikti
        assert 'HIZLI BAŞVURU' in cikti

    def test_cok_satirli_blok(self, monkeypatch, capsys):
        from pars.cekirdek.repl import repl_baslat
        self._girdiler(monkeypatch, [
            'eğer doğru:', '    yaz("evet")', '', '.cikis',
        ])
        repl_baslat()
        assert 'evet' in capsys.readouterr().out

    def test_calistirma_hatasi(self, monkeypatch, capsys):
        from pars.cekirdek.repl import repl_baslat
        self._girdiler(monkeypatch, ['1 / 0', '.cikis'])
        repl_baslat()
        cikti = capsys.readouterr()
        assert 'Sıfıra' in (cikti.err + cikti.out) or 'ZeroDivision' in (cikti.err + cikti.out)

    def test_eof_ve_klavye_kesmesi(self, monkeypatch, capsys):
        from pars.cekirdek.repl import repl_baslat
        self._girdiler(monkeypatch, [EOFError()])
        repl_baslat()
        assert 'Görüşürüz' in capsys.readouterr().out

        self._girdiler(monkeypatch, [KeyboardInterrupt()])
        repl_baslat()
        assert 'Görüşürüz' in capsys.readouterr().out
