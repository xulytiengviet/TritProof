#include "tritproof.h"
static int valid(int x){return x>=-1 && x<=1;}
int tp_b27_decode(const int8_t t[3],uint8_t *id){
 if(!t||!id||!valid(t[0])||!valid(t[1])||!valid(t[2]))return -1;
 *id=(uint8_t)(13+9*t[0]+3*t[1]+t[2]);return 0;
}
int tp_crt_join(unsigned a,unsigned b,unsigned *x){
 if(!x||a>=4||b>=27)return -1;
 *x=(81*a+28*b)%108;return 0;
}
int tp_t5_encode(const int8_t *t,size_t n,uint8_t *out){
 if(!t||!out||n<1||n>5)return -1;
 unsigned b=0;for(size_t i=0;i<5;i++){if(i<n&&!valid(t[i]))return -1;b=3*b+(i<n?(unsigned)(t[i]+1):0);}
 *out=(uint8_t)b;return 0;
}
int tp_t5_decode(uint8_t b,size_t n,int8_t *out){
 if(!out||b>242||n<1||n>5)return -1;
 int8_t a[5];for(size_t i=5;i>0;i--){a[i-1]=(int8_t)((int)(b%3)-1);b/=3;}
 for(size_t i=n;i<5;i++)if(a[i]!=-1)return -1;
 for(size_t i=0;i<n;i++)out[i]=a[i];
 return 0;
}
int tp_dot(const int8_t *x,const int8_t *w,size_t n,int32_t *out){
 if(!x||!w||!out||n>16777215u)return -1;
 int32_t s=0;for(size_t i=0;i<n;i++){if(!valid(w[i]))return -1;s+=(int32_t)x[i]*(int32_t)w[i];}
 *out=s;return 0;
}
