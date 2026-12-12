/*
 * parsc - PARS dilinin saf C11 derleyici cekirdegi.
 * Ortak tanimlar: hata tasima ve raporlama.
 */
#ifndef PARSC_H
#define PARSC_H

#include <stdarg.h>
#include <stddef.h>
#include <stdio.h>

/* Derleme hatasini satir numarasi ve Turkce mesajla tasir. */
typedef struct {
    int satir;
    char mesaj[512];
} Hata;

/* Hatayi doldurur; mesaj bicimi printf gibidir. */
static inline void hata_ayarla(Hata *hata, int satir, const char *bicim, ...)
{
    va_list argumanlar;

    hata->satir = satir;
    va_start(argumanlar, bicim);
    vsnprintf(hata->mesaj, sizeof hata->mesaj, bicim, argumanlar);
    va_end(argumanlar);
}

#endif /* PARSC_H */
