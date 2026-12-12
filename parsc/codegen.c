/*
 * parsc codegen: AST'yi temiz bir C11 programina cevirir.
 *
 * Degerler tek bir yardimci tiple temsil edilir (tam / ondalik / metin).
 * Boylece yaz(42) "42" basar, yaz(42.0) ise "42.0" basar.
 * Turkce tanimlayicilar ASCII guvenli adlara eslenir; cakisma olursa
 * son ek eklenir (or. v_x, v_x_2).
 */
#include "codegen.h"

#include <stdlib.h>
#include <string.h>

#define EN_FAZLA_DEGISKEN 4096
#define HAM_AD_UZUNLUGU 96
#define ASCII_AD_UZUNLUGU 128

typedef struct {
    const char *turkce;
    char ascii[ASCII_AD_UZUNLUGU];
} Degisken;

typedef struct {
    Degisken ogeler[EN_FAZLA_DEGISKEN];
    size_t adet;
} DegiskenTablosu;

static const char *const ON_BOLUM =
    "#include <stdio.h>\n"
    "#include <stdlib.h>\n"
    "#include <string.h>\n"
    "\n"
    "/* parsc tarafindan uretilen yardimci deger turu. */\n"
    "typedef struct {\n"
    "    int tur; /* 0: tam, 1: ondalik, 2: metin */\n"
    "    long long tam_deger;\n"
    "    double ondalik_deger;\n"
    "    const char *metin_deger;\n"
    "} Deger;\n"
    "\n"
    "static inline Deger Tam(long long v)\n"
    "{\n"
    "    Deger d;\n"
    "    d.tur = 0;\n"
    "    d.tam_deger = v;\n"
    "    d.ondalik_deger = (double)v;\n"
    "    d.metin_deger = NULL;\n"
    "    return d;\n"
    "}\n"
    "\n"
    "static inline Deger Ondalik(double v)\n"
    "{\n"
    "    Deger d;\n"
    "    d.tur = 1;\n"
    "    d.tam_deger = (long long)v;\n"
    "    d.ondalik_deger = v;\n"
    "    d.metin_deger = NULL;\n"
    "    return d;\n"
    "}\n"
    "\n"
    "static inline Deger Metin(const char *v)\n"
    "{\n"
    "    Deger d;\n"
    "    d.tur = 2;\n"
    "    d.tam_deger = 0;\n"
    "    d.ondalik_deger = 0.0;\n"
    "    d.metin_deger = v;\n"
    "    return d;\n"
    "}\n"
    "\n"
    "static inline int Dogru(Deger d)\n"
    "{\n"
    "    if (d.tur == 2)\n"
    "        return d.metin_deger != NULL && d.metin_deger[0] != '\\0';\n"
    "    if (d.tur == 0)\n"
    "        return d.tam_deger != 0;\n"
    "    return d.ondalik_deger != 0.0;\n"
    "}\n"
    "\n"
    "static inline void Yaz(Deger d)\n"
    "{\n"
    "    if (d.tur == 2) {\n"
    "        printf(\"%s\", d.metin_deger);\n"
    "    } else if (d.tur == 0) {\n"
    "        printf(\"%lld\", d.tam_deger);\n"
    "    } else {\n"
    "        char tampon[128];\n"
    "        int uzunluk = snprintf(tampon, sizeof tampon, \"%g\", d.ondalik_deger);\n"
    "        if (uzunluk < 0)\n"
    "            return;\n"
    "        if (strchr(tampon, '.') == NULL && strchr(tampon, 'e') == NULL &&\n"
    "            strchr(tampon, 'E') == NULL)\n"
    "            printf(\"%s.0\", tampon);\n"
    "        else\n"
    "            printf(\"%s\", tampon);\n"
    "    }\n"
    "}\n"
    "\n"
    "static inline void SayiBekle(Deger d)\n"
    "{\n"
    "    if (d.tur == 2) {\n"
    "        fprintf(stderr, \"parsc hatasi: metin ile aritmetik islem yapilamaz\\n\");\n"
    "        exit(1);\n"
    "    }\n"
    "}\n"
    "\n"
    "static inline Deger Ekle(Deger a, Deger b)\n"
    "{\n"
    "    if (a.tur == 2 && b.tur == 2) {\n"
    "        size_t uzunluk = strlen(a.metin_deger) + strlen(b.metin_deger) + 1;\n"
    "        char *sonuc = (char *)malloc(uzunluk);\n"
    "        if (sonuc == NULL) {\n"
    "            fprintf(stderr, \"parsc hatasi: bellek yetersiz\\n\");\n"
    "            exit(1);\n"
    "        }\n"
    "        strcpy(sonuc, a.metin_deger);\n"
    "        strcat(sonuc, b.metin_deger);\n"
    "        return Metin(sonuc);\n"
    "    }\n"
    "    SayiBekle(a);\n"
    "    SayiBekle(b);\n"
    "    if (a.tur == 0 && b.tur == 0)\n"
    "        return Tam(a.tam_deger + b.tam_deger);\n"
    "    return Ondalik(a.ondalik_deger + b.ondalik_deger);\n"
    "}\n"
    "\n"
    "static inline Deger Cikar(Deger a, Deger b)\n"
    "{\n"
    "    SayiBekle(a);\n"
    "    SayiBekle(b);\n"
    "    if (a.tur == 0 && b.tur == 0)\n"
    "        return Tam(a.tam_deger - b.tam_deger);\n"
    "    return Ondalik(a.ondalik_deger - b.ondalik_deger);\n"
    "}\n"
    "\n"
    "static inline Deger Carp(Deger a, Deger b)\n"
    "{\n"
    "    SayiBekle(a);\n"
    "    SayiBekle(b);\n"
    "    if (a.tur == 0 && b.tur == 0)\n"
    "        return Tam(a.tam_deger * b.tam_deger);\n"
    "    return Ondalik(a.ondalik_deger * b.ondalik_deger);\n"
    "}\n"
    "\n"
    "static inline Deger Bol(Deger a, Deger b)\n"
    "{\n"
    "    SayiBekle(a);\n"
    "    SayiBekle(b);\n"
    "    if ((b.tur == 0 && b.tam_deger == 0) || (b.tur == 1 && b.ondalik_deger == 0.0)) {\n"
    "        fprintf(stderr, \"parsc hatasi: sifira bolme\\n\");\n"
    "        exit(1);\n"
    "    }\n"
    "    return Ondalik(a.ondalik_deger / b.ondalik_deger);\n"
    "}\n"
    "\n"
    "static inline Deger Mod(Deger a, Deger b)\n"
    "{\n"
    "    SayiBekle(a);\n"
    "    SayiBekle(b);\n"
    "    if (a.tur != 0 || b.tur != 0) {\n"
    "        fprintf(stderr, \"parsc hatasi: %% isleci yalnizca tam sayilarla kullanilabilir\\n\");\n"
    "        exit(1);\n"
    "    }\n"
    "    if (b.tam_deger == 0) {\n"
    "        fprintf(stderr, \"parsc hatasi: sifira bolme\\n\");\n"
    "        exit(1);\n"
    "    }\n"
    "    return Tam(a.tam_deger % b.tam_deger);\n"
    "}\n"
    "\n"
    "static inline Deger Eksi(Deger a)\n"
    "{\n"
    "    SayiBekle(a);\n"
    "    if (a.tur == 0)\n"
    "        return Tam(-a.tam_deger);\n"
    "    return Ondalik(-a.ondalik_deger);\n"
    "}\n"
    "\n"
    "static inline int Karsilastir(Deger a, Deger b)\n"
    "{\n"
    "    if (a.tur == 2 || b.tur == 2) {\n"
    "        if (a.tur != 2 || b.tur != 2) {\n"
    "            fprintf(stderr, \"parsc hatasi: metin ve sayi karsilastirilamaz\\n\");\n"
    "            exit(1);\n"
    "        }\n"
    "        return strcmp(a.metin_deger, b.metin_deger);\n"
    "    }\n"
    "    if (a.tur == 0 && b.tur == 0) {\n"
    "        if (a.tam_deger < b.tam_deger)\n"
    "            return -1;\n"
    "        if (a.tam_deger > b.tam_deger)\n"
    "            return 1;\n"
    "        return 0;\n"
    "    }\n"
    "    if (a.ondalik_deger < b.ondalik_deger)\n"
    "        return -1;\n"
    "    if (a.ondalik_deger > b.ondalik_deger)\n"
    "        return 1;\n"
    "    return 0;\n"
    "}\n"
    "\n"
    "static inline Deger Esit(Deger a, Deger b) { return Tam(Karsilastir(a, b) == 0); }\n"
    "static inline Deger EsitDegil(Deger a, Deger b) { return Tam(Karsilastir(a, b) != 0); }\n"
    "static inline Deger Kucuk(Deger a, Deger b) { return Tam(Karsilastir(a, b) < 0); }\n"
    "static inline Deger Buyuk(Deger a, Deger b) { return Tam(Karsilastir(a, b) > 0); }\n"
    "static inline Deger KucukEsit(Deger a, Deger b) { return Tam(Karsilastir(a, b) <= 0); }\n"
    "static inline Deger BuyukEsit(Deger a, Deger b) { return Tam(Karsilastir(a, b) >= 0); }\n"
    "\n";

static void girinti_yaz(FILE *cikti, int derinlik)
{
    int i;

    for (i = 0; i < derinlik; i++) {
        fputs("    ", cikti);
    }
}

/*
 * Turkce karakterleri ASCII karsiliklarina cevirir:
 * i -> i, s -> s, g -> g, u -> u, o -> o, c -> c (buyuk harfler korunur).
 * Baska ASCII disi baytlar '_' olur.
 */
static int turkce_harf_esle(const unsigned char *p, char *ascii)
{
    if (p[0] == 0xC3) {
        switch (p[1]) {
        case 0xA7: *ascii = 'c'; return 2; /* c */
        case 0x87: *ascii = 'C'; return 2; /* C */
        case 0xB6: *ascii = 'o'; return 2; /* o */
        case 0x96: *ascii = 'O'; return 2; /* O */
        case 0xBC: *ascii = 'u'; return 2; /* u */
        case 0x9C: *ascii = 'U'; return 2; /* U */
        default: return 0;
        }
    }
    if (p[0] == 0xC4) {
        switch (p[1]) {
        case 0x9F: *ascii = 'g'; return 2; /* g */
        case 0x9E: *ascii = 'G'; return 2; /* G */
        case 0xB1: *ascii = 'i'; return 2; /* i (noktasiz) */
        case 0xB0: *ascii = 'I'; return 2; /* I (noktali) */
        default: return 0;
        }
    }
    if (p[0] == 0xC5) {
        switch (p[1]) {
        case 0x9F: *ascii = 's'; return 2; /* s */
        case 0x9E: *ascii = 'S'; return 2; /* S */
        default: return 0;
        }
    }
    return 0;
}

static void ascii_ada_cevir(const char *girdi, char *cikti, size_t boyut)
{
    const unsigned char *p = (const unsigned char *)girdi;
    size_t i = 0;
    size_t j = 0;

    while (p[i] != '\0' && j + 1 < boyut) {
        char ascii;
        int uzunluk = turkce_harf_esle(p + i, &ascii);

        if (uzunluk > 0) {
            cikti[j++] = ascii;
            i += (size_t)uzunluk;
        } else if (p[i] < 0x80) {
            unsigned char c = p[i];

            if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') ||
                (c >= '0' && c <= '9') || c == '_') {
                cikti[j++] = (char)c;
            } else {
                cikti[j++] = '_';
            }
            i++;
        } else {
            cikti[j++] = '_';
            i++;
        }
    }
    cikti[j] = '\0';

    if (j == 0) {
        snprintf(cikti, boyut, "degisken");
    } else if (cikti[0] >= '0' && cikti[0] <= '9') {
        size_t uzunluk = strlen(cikti);

        if (uzunluk + 3 <= boyut) {
            memmove(cikti + 2, cikti, uzunluk + 1);
            cikti[0] = 'd';
            cikti[1] = '_';
        }
    }
}

static Degisken *degisken_bul(DegiskenTablosu *tablo, const char *ad)
{
    size_t i;

    for (i = 0; i < tablo->adet; i++) {
        if (strcmp(tablo->ogeler[i].turkce, ad) == 0) {
            return &tablo->ogeler[i];
        }
    }
    return NULL;
}

static int ascii_ad_kullaniliyor(const DegiskenTablosu *tablo, const char *ascii)
{
    size_t i;

    for (i = 0; i < tablo->adet; i++) {
        if (strcmp(tablo->ogeler[i].ascii, ascii) == 0) {
            return 1;
        }
    }
    return 0;
}

static int degisken_ekle(DegiskenTablosu *tablo, const char *ad, Hata *hata)
{
    char ham[HAM_AD_UZUNLUGU];
    char aday[ASCII_AD_UZUNLUGU];
    int son_ek = 2;

    if (ad == NULL || degisken_bul(tablo, ad) != NULL) {
        return 1;
    }
    if (tablo->adet >= EN_FAZLA_DEGISKEN) {
        hata_ayarla(hata, 0, "cok fazla degisken (en fazla %d)", EN_FAZLA_DEGISKEN);
        return 0;
    }
    ascii_ada_cevir(ad, ham, sizeof ham);
    snprintf(aday, sizeof aday, "v_%s", ham);
    while (ascii_ad_kullaniliyor(tablo, aday)) {
        snprintf(aday, sizeof aday, "v_%s_%d", ham, son_ek);
        son_ek++;
    }
    tablo->ogeler[tablo->adet].turkce = ad;
    snprintf(tablo->ogeler[tablo->adet].ascii, sizeof tablo->ogeler[tablo->adet].ascii, "%s", aday);
    tablo->adet++;
    return 1;
}

static const char *degisken_ascii(const DegiskenTablosu *tablo, const char *ad)
{
    size_t i;

    for (i = 0; i < tablo->adet; i++) {
        if (strcmp(tablo->ogeler[i].turkce, ad) == 0) {
            return tablo->ogeler[i].ascii;
        }
    }
    return "v_bilinmeyen";
}

static int degiskenleri_topla(const Dugum *d, DegiskenTablosu *tablo, Hata *hata)
{
    if (d == NULL) {
        return 1;
    }
    if (d->tur == DUGUM_DEGISKEN || d->tur == DUGUM_ATAMA) {
        if (!degisken_ekle(tablo, d->metin, hata)) {
            return 0;
        }
    }
    if (!degiskenleri_topla(d->sol, tablo, hata)) {
        return 0;
    }
    if (!degiskenleri_topla(d->sag, tablo, hata)) {
        return 0;
    }
    if (!degiskenleri_topla(d->kosul, tablo, hata)) {
        return 0;
    }
    if (!degiskenleri_topla(d->govde, tablo, hata)) {
        return 0;
    }
    if (!degiskenleri_topla(d->degilse_govde, tablo, hata)) {
        return 0;
    }
    if (!degiskenleri_topla(d->argumanlar, tablo, hata)) {
        return 0;
    }
    return degiskenleri_topla(d->sonraki, tablo, hata);
}

static const char *islem_fonksiyonu(const char *islec)
{
    if (strcmp(islec, "+") == 0) return "Ekle";
    if (strcmp(islec, "-") == 0) return "Cikar";
    if (strcmp(islec, "*") == 0) return "Carp";
    if (strcmp(islec, "/") == 0) return "Bol";
    if (strcmp(islec, "%") == 0) return "Mod";
    if (strcmp(islec, "==") == 0) return "Esit";
    if (strcmp(islec, "!=") == 0) return "EsitDegil";
    if (strcmp(islec, "<") == 0) return "Kucuk";
    if (strcmp(islec, ">") == 0) return "Buyuk";
    if (strcmp(islec, "<=") == 0) return "KucukEsit";
    if (strcmp(islec, ">=") == 0) return "BuyukEsit";
    return NULL;
}

static void metin_yaz_guvenli(const char *metin, FILE *cikti)
{
    const unsigned char *p = (const unsigned char *)metin;

    while (*p != '\0') {
        switch (*p) {
        case '"': fputs("\\\"", cikti); break;
        case '\\': fputs("\\\\", cikti); break;
        case '\n': fputs("\\n", cikti); break;
        case '\t': fputs("\\t", cikti); break;
        case '\r': fputs("\\r", cikti); break;
        default:
            if (*p < 0x20) {
                fprintf(cikti, "\\%03o", (unsigned)*p);
            } else {
                fputc((int)*p, cikti);
            }
            break;
        }
        p++;
    }
}

static int ifade_uret(const Dugum *d, FILE *cikti, const DegiskenTablosu *tablo, Hata *hata)
{
    switch (d->tur) {
    case DUGUM_SAYI:
        fprintf(cikti, "Tam(%lldLL)", d->tam_deger);
        return 1;
    case DUGUM_ONDALIK:
        fprintf(cikti, "Ondalik(%.17g)", d->ondalik_deger);
        return 1;
    case DUGUM_METIN:
        fputs("Metin(\"", cikti);
        metin_yaz_guvenli(d->metin, cikti);
        fputs("\")", cikti);
        return 1;
    case DUGUM_DEGISKEN:
        fputs(degisken_ascii(tablo, d->metin), cikti);
        return 1;
    case DUGUM_IKILI_ISLEM: {
        const char *islev = islem_fonksiyonu(d->metin);

        if (islev == NULL) {
            hata_ayarla(hata, d->satir, "bilinmeyen islec: %s", d->metin);
            return 0;
        }
        fprintf(cikti, "%s(", islev);
        if (!ifade_uret(d->sol, cikti, tablo, hata)) {
            return 0;
        }
        fputs(", ", cikti);
        if (!ifade_uret(d->sag, cikti, tablo, hata)) {
            return 0;
        }
        fputs(")", cikti);
        return 1;
    }
    case DUGUM_TEKLI_EKSI:
        fputs("Eksi(", cikti);
        if (!ifade_uret(d->sol, cikti, tablo, hata)) {
            return 0;
        }
        fputs(")", cikti);
        return 1;
    default:
        hata_ayarla(hata, d->satir, "ifade bekleniyordu");
        return 0;
    }
}

static int blok_uret(const Dugum *ilk, FILE *cikti, int derinlik,
                     const DegiskenTablosu *tablo, Hata *hata);

static int deyim_uret(const Dugum *d, FILE *cikti, int derinlik,
                      const DegiskenTablosu *tablo, Hata *hata)
{
    switch (d->tur) {
    case DUGUM_ATAMA:
        girinti_yaz(cikti, derinlik);
        fprintf(cikti, "%s = ", degisken_ascii(tablo, d->metin));
        if (!ifade_uret(d->sol, cikti, tablo, hata)) {
            return 0;
        }
        fputs(";\n", cikti);
        return 1;
    case DUGUM_YAZ: {
        const Dugum *arg = d->argumanlar;
        int ilk = 1;

        while (arg != NULL) {
            if (!ilk) {
                girinti_yaz(cikti, derinlik);
                fputs("printf(\" \");\n", cikti);
            }
            girinti_yaz(cikti, derinlik);
            fputs("Yaz(", cikti);
            if (!ifade_uret(arg, cikti, tablo, hata)) {
                return 0;
            }
            fputs(");\n", cikti);
            ilk = 0;
            arg = arg->sonraki;
        }
        girinti_yaz(cikti, derinlik);
        fputs("printf(\"\\n\");\n", cikti);
        return 1;
    }
    case DUGUM_EGER:
        girinti_yaz(cikti, derinlik);
        fputs("if (Dogru(", cikti);
        if (!ifade_uret(d->kosul, cikti, tablo, hata)) {
            return 0;
        }
        fputs(")) {\n", cikti);
        if (!blok_uret(d->govde, cikti, derinlik + 1, tablo, hata)) {
            return 0;
        }
        if (d->degilse_govde != NULL) {
            girinti_yaz(cikti, derinlik);
            fputs("} else {\n", cikti);
            if (!blok_uret(d->degilse_govde, cikti, derinlik + 1, tablo, hata)) {
                return 0;
            }
        }
        girinti_yaz(cikti, derinlik);
        fputs("}\n", cikti);
        return 1;
    case DUGUM_IKEN:
        girinti_yaz(cikti, derinlik);
        fputs("while (Dogru(", cikti);
        if (!ifade_uret(d->kosul, cikti, tablo, hata)) {
            return 0;
        }
        fputs(")) {\n", cikti);
        if (!blok_uret(d->govde, cikti, derinlik + 1, tablo, hata)) {
            return 0;
        }
        girinti_yaz(cikti, derinlik);
        fputs("}\n", cikti);
        return 1;
    default:
        hata_ayarla(hata, d->satir, "beklenmeyen deyim turu");
        return 0;
    }
}

static int blok_uret(const Dugum *ilk, FILE *cikti, int derinlik,
                     const DegiskenTablosu *tablo, Hata *hata)
{
    const Dugum *d = ilk;

    while (d != NULL) {
        if (!deyim_uret(d, cikti, derinlik, tablo, hata)) {
            return 0;
        }
        d = d->sonraki;
    }
    return 1;
}

int c_kodu_uret(const Dugum *kok, FILE *cikti, Hata *hata)
{
    DegiskenTablosu tablo;
    size_t i;

    tablo.adet = 0;
    if (!degiskenleri_topla(kok, &tablo, hata)) {
        return 0;
    }
    fputs(ON_BOLUM, cikti);
    fputs("int main(void)\n{\n", cikti);
    for (i = 0; i < tablo.adet; i++) {
        fprintf(cikti, "    Deger %s = Tam(0);\n", tablo.ogeler[i].ascii);
    }
    if (tablo.adet > 0) {
        fputc('\n', cikti);
    }
    if (!blok_uret(kok, cikti, 1, &tablo, hata)) {
        return 0;
    }
    fputs("    return 0;\n}\n", cikti);
    return 1;
}
