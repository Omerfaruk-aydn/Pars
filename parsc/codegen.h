/*
 * parsc codegen arayuzu: AST'yi C11 koduna cevirir.
 */
#ifndef PARSC_CODEGEN_H
#define PARSC_CODEGEN_H

#include <stdio.h>

#include "parser.h"
#include "parsc.h"

/* AST'yi cikti akimina yazar; hata durumunda 0 doner ve *hata doldurulur. */
int c_kodu_uret(const Dugum *kok, FILE *cikti, Hata *hata);

#endif /* PARSC_CODEGEN_H */
