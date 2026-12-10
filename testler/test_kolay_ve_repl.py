"""Kolay / Süper Kolay mod çeviri testleri."""

from pars.cekirdek.kolay import (
    _kosul_cevir,
    _ozel_komut,
    kolay_cevir,
    kolay_dosya_calistir,
)
from pars.cekirdek.super_kolay import (
    _dogal_cevir,
    _metin_duzenle,
    super_kolay_cevir,
)


class TestSuperKolay:
    def test_bos_satir_ve_yorum(self):
        assert super_kolay_cevir('') == ''
        assert super_kolay_cevir('# yorum') == '# yorum'
        assert super_kolay_cevir('merhaba yaz\n\n# not') == (
            'yaz("Merhaba")\n\n# not'
        )

    def test_yazdirma(self):
        assert _dogal_cevir('merhaba dunya yaz', 'merhaba dunya yaz') == (
            'yaz("Merhaba dunya")'
        )
        assert _dogal_cevir('merhaba dunya yazdir', 'x') == 'yaz("Merhaba dunya")'
        # İlk "yaz" kuralı daha önce eşleştiği için "ekrana" metne dahil olur.
        assert _dogal_cevir('x ekrana yaz', 'x') == 'yaz("X ekrana")'
        assert _dogal_cevir('merhaba', 'merhaba') == 'yaz("merhaba")'

    def test_tek_kelime_istisnalari(self):
        assert _dogal_cevir('son', 'son') == 'son'
        assert _dogal_cevir('degilse', 'x') == 'değilse:'
        assert _dogal_cevir('değilse', 'x') == 'değilse:'
        assert _dogal_cevir('ise', 'ise') == 'ise'

    def test_girdi(self):
        assert _dogal_cevir('ismini ogren', 'x') == 'ismini = girdial("ismini: ")'
        assert _dogal_cevir('isim al', 'x') == 'isim = girdial("isim: ")'
        assert _dogal_cevir('kac yasin ogren', 'x') == 'girdial("kac yasin: ")'

    def test_dongu(self):
        assert _dogal_cevir('5 kere say', 'x') == 'için i içinde aralık(5):'
        assert _dogal_cevir('3 kez tekrarla', 'x') == 'için i içinde aralık(3):'
        assert _dogal_cevir('1 den 10 a kadar say', 'x') == (
            'için i içinde aralık(1, 10 + 1):'
        )
        assert _dogal_cevir('her sayiyi goster', 'x') == 'için sayiyi içinde sayiyi:'

    def test_kosul(self):
        assert _dogal_cevir('eger x 5 buyukse', 'x') == 'eğer x > 5:'
        assert _dogal_cevir('x 5 kucukse', 'x') == 'eğer x < 5:'
        assert _dogal_cevir('x 5 esitse', 'x') == 'eğer x == 5:'
        assert _dogal_cevir('sayi 5 buyuk mi?', 'x') == 'eğer sayi > 5:'

    def test_fonksiyon_ve_donus(self):
        assert _dogal_cevir('topla a ve b yap', 'x') == 'fonksiyon topla(a, b):'
        assert _dogal_cevir('topla a yap', 'x') == 'fonksiyon topla(a):'
        assert _dogal_cevir('sonuc dondur', 'x') == 'döndür sonuc'

    def test_islemler(self):
        assert _dogal_cevir('x i 2 ile carp', 'x') == 'x = x * 2'
        assert _dogal_cevir('x i 2 ye bol', 'x') == 'x = x / 2'
        assert _dogal_cevir('x e 5 ekle', 'x') == 'x = x + 5'
        assert _dogal_cevir('x ten 1 cikar', 'x') == 'x = x - 1'

    def test_liste_islemleri(self):
        assert _dogal_cevir('sayilari sirala', 'x') == 'sayilari = sırala(sayilari)'
        assert _dogal_cevir('sayilari tersle', 'x') == (
            'sayilari = list(reversed(sayilari))'
        )
        assert _dogal_cevir('x toplamini bul', 'x') == 'yaz(toplam(x))'
        assert _dogal_cevir('x uzunlugunu bul', 'x') == 'yaz(uzunluk(x))'

    def test_hata_ve_blok(self):
        # Tek kelimeler önce genel "yaz" kuralına takılır (bilinen davranış).
        assert _dogal_cevir('dene', 'x') == 'yaz("dene")'
        assert _dogal_cevir('bitir', 'x') == 'yaz("bitir")'
        assert _dogal_cevir('hata yakala', 'x') == 'hariç Hata:'
        assert _dogal_cevir('degilse', 'x') == 'değilse:'

    def test_bilinmeyen_satir_korunur(self):
        assert _dogal_cevir('x = 5', 'x = 5') == 'x = 5'

    def test_metin_duzenle(self):
        assert _metin_duzenle('') == ''
        assert _metin_duzenle('merhaba') == 'Merhaba'


class TestKolay:
    def test_bos_satir_yorum(self):
        assert kolay_cevir('') == ''
        assert kolay_cevir('# not') == '# not'

    def test_blok_kapatma(self):
        kod = '5 kez tekrarla i\nyaz i\nson'
        assert kolay_cevir(kod) == 'için i içinde aralık(5):\n    yaz(i)'

    def test_degilse_ve_yoksa(self):
        assert kolay_cevir('değilse') == 'değilse:'
        assert kolay_cevir('yoksa x 5 büyükse ise') == 'yoksa x > 5:'

    def test_donguler(self):
        assert kolay_cevir('3 kez tekrarla') == 'için i içinde aralık(3):'
        assert kolay_cevir('her e için liste') == 'için e içinde liste:'
        assert kolay_cevir('her e icin liste') == 'için e içinde liste:'

    def test_fonksiyon(self):
        assert kolay_cevir('topla a b yap') == 'fonksiyon topla(a, b):'

    def test_kosullar(self):
        assert kolay_cevir('eğer x 5 büyükse') == 'eğer x > 5:'
        assert kolay_cevir('eger x 5 büyükse') == 'eger x > 5:'

    def test_atamalar(self):
        assert kolay_cevir('x = say oku Yaş') == 'x = tam_sayı(girdial("Yaş"))'
        assert kolay_cevir('x = oku Ad') == 'x = girdial("Ad")'
        assert kolay_cevir('x = listele a, b') == 'x = ["a", "b"]'

    def test_kosul_cevir(self):
        assert _kosul_cevir('x 5 büyükse') == 'x > 5'
        assert _kosul_cevir('x 5 küçükse') == 'x < 5'
        assert _kosul_cevir('x 5 eşitse') == 'x == 5'
        assert _kosul_cevir('x 5 eşit değilse') == 'x != 5'
        assert _kosul_cevir('x 5 büyük eşit') == 'x >= 5'
        assert _kosul_cevir('x 5 küçük eşit') == 'x <= 5'
        assert _kosul_cevir('x eşittir 5') == 'x == 5'
        assert _kosul_cevir('x esittir 5') == 'x == 5'
        assert _kosul_cevir('x 5 büyükse ise') == 'x > 5'

    def test_ozel_komutlar(self):
        assert _ozel_komut('yaz: merhaba', 0) == 'yaz("merhaba")'
        assert _ozel_komut('yaz merhaba dunya', 0) == 'yaz("merhaba dunya")'
        assert _ozel_komut('yaz (1+2)', 0) == 'yaz(1+2)'
        assert _ozel_komut('yaz f"x"', 0) == 'yaz(f"x")'
        assert _ozel_komut('yaz x', 0) == 'yaz(x)'
        assert _ozel_komut('oku ad', 0) == 'girdial("ad")'
        assert _ozel_komut('bekle 2', 0) == 'zaman.bekle(2)'
        assert _ozel_komut('listele a, b', 0) == '["a", "b"]'
        assert _ozel_komut('say 5', 0) == 'tam_sayı(5)'
        assert _ozel_komut('ekle liste 3', 0) == 'liste.append(3)'
        assert _ozel_komut('bilinmeyen', 0) == ''

    def test_dosya_calistir(self, tmp_path):
        dosya = tmp_path / 'a.kolay'
        dosya.write_text('yaz merhaba', encoding='utf-8')
        assert kolay_dosya_calistir(str(dosya)) == 'yaz(merhaba)'
