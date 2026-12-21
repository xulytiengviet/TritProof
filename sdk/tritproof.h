#ifndef TRITPROOF_H
#define TRITPROOF_H
#include <stddef.h>
#include <stdint.h>
/* Caller supplies valid non-overlapping arrays; errors leave output unchanged. */
int tp_b27_decode(const int8_t t[3], uint8_t *id);
int tp_crt_join(unsigned a,unsigned b,unsigned *x);
int tp_t5_encode(const int8_t *t,size_t n,uint8_t *out);
int tp_t5_decode(uint8_t b,size_t n,int8_t *out);
int tp_dot(const int8_t *x,const int8_t *w,size_t n,int32_t *out);
#endif
