/*
 * MEMRISTIVE LEDGER SEED v0
 * The book as a memristive substrate: the state is the integral of what passed through.
 *
 * State, mirroring the memristor seed's (c, r, D):
 *   c  articles passed through (the cycle counter)
 *   H  32-byte chain state: H_0 = 0^32, H_n = SHA256(H_{n-1} || SHA256(article_n))
 *      -> H is the memory. Change one byte of any article and every H after it changes.
 *   D  integrity debt: claims the book makes that its own text does not back
 *      D = |claimed_articles - c| + duplicate-title pairs
 *
 * Portable C11, 32-bit clean: no __int128, no floating point, no libc beyond stdio/string.
 * Builds for hosts, ARM Cortex-M4 and RV32IMC alike.
 *
 * usage: book_kernel <articles.txt> <claimed_count> [expected_head_hex]
 * exit 0 when every check passes; 1 when the head differs from expected; 2 on I/O error.
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

/* ── SHA-256 (FIPS 180-4), 32-bit words only ─────────────────────────── */
typedef struct { uint32_t h[8]; uint8_t buf[64]; uint32_t n; uint32_t len_lo, len_hi; } sha_t;
static const uint32_t K[64] = {
0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
#define ROR(x,n) (((x)>>(n))|((x)<<(32-(n))))
static void sha_block(sha_t *s, const uint8_t *p) {
    uint32_t w[64], a,b,c,d,e,f,g,h,t1,t2; int i;
    for (i=0;i<16;i++) w[i]=(uint32_t)p[4*i]<<24|(uint32_t)p[4*i+1]<<16|(uint32_t)p[4*i+2]<<8|p[4*i+3];
    for (;i<64;i++) w[i]=(ROR(w[i-2],17)^ROR(w[i-2],19)^(w[i-2]>>10))+w[i-7]
                        +(ROR(w[i-15],7)^ROR(w[i-15],18)^(w[i-15]>>3))+w[i-16];
    a=s->h[0];b=s->h[1];c=s->h[2];d=s->h[3];e=s->h[4];f=s->h[5];g=s->h[6];h=s->h[7];
    for (i=0;i<64;i++){
        t1=h+(ROR(e,6)^ROR(e,11)^ROR(e,25))+((e&f)^(~e&g))+K[i]+w[i];
        t2=(ROR(a,2)^ROR(a,13)^ROR(a,22))+((a&b)^(a&c)^(b&c));
        h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    }
    s->h[0]+=a;s->h[1]+=b;s->h[2]+=c;s->h[3]+=d;s->h[4]+=e;s->h[5]+=f;s->h[6]+=g;s->h[7]+=h;
}
static void sha_init(sha_t *s){
    static const uint32_t iv[8]={0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19};
    memcpy(s->h,iv,sizeof iv); s->n=0; s->len_lo=s->len_hi=0;
}
static void sha_update(sha_t *s, const uint8_t *p, size_t len){
    while (len--) {
        s->buf[s->n++]=*p++;
        if ((s->len_lo+=8)<8) s->len_hi++;          /* 64-bit bit-length in two words */
        if (s->n==64){ sha_block(s,s->buf); s->n=0; }
    }
}
static void sha_final(sha_t *s, uint8_t out[32]){
    uint32_t lo=s->len_lo, hi=s->len_hi; int i;
    s->buf[s->n++]=0x80;
    if (s->n>56){ while(s->n<64) s->buf[s->n++]=0; sha_block(s,s->buf); s->n=0; }
    while (s->n<56) s->buf[s->n++]=0;
    for (i=0;i<4;i++){ s->buf[56+i]=(uint8_t)(hi>>(24-8*i)); s->buf[60+i]=(uint8_t)(lo>>(24-8*i)); }
    sha_block(s,s->buf);
    for (i=0;i<8;i++){ out[4*i]=(uint8_t)(s->h[i]>>24); out[4*i+1]=(uint8_t)(s->h[i]>>16);
                       out[4*i+2]=(uint8_t)(s->h[i]>>8); out[4*i+3]=(uint8_t)s->h[i]; }
}
static void sha256(const uint8_t *p, size_t n, uint8_t out[32]){ sha_t s; sha_init(&s); sha_update(&s,p,n); sha_final(&s,out); }

/* ── the ledger state ────────────────────────────────────────────────── */
#define MAXA 512
typedef struct {
    uint32_t c;              /* articles passed                       */
    uint8_t  H[32];          /* chain memory                          */
    uint32_t D;              /* integrity debt                        */
    uint32_t per_phase[64];  /* articles per phase                    */
    uint32_t dup_pairs;      /* duplicate-title pairs                 */
} ledger_t;

static void ledger_step(ledger_t *L, const uint8_t *rec, size_t n){
    uint8_t h[32], cat[64];
    sha256(rec, n, h);
    memcpy(cat, L->H, 32); memcpy(cat+32, h, 32);
    sha256(cat, 64, L->H);
    L->c++;
}
static void hex(const uint8_t *b, char *o){ static const char *x="0123456789abcdef"; int i;
    for(i=0;i<32;i++){o[2*i]=x[b[i]>>4];o[2*i+1]=x[b[i]&15];} o[64]=0; }

int main(int argc, char **argv){
    if (argc<3){ fprintf(stderr,"usage: %s articles.txt claimed [expected_head]\n",argv[0]); return 2; }
    FILE *f=fopen(argv[1],"rb"); if(!f){ perror(argv[1]); return 2; }
    static uint8_t text[1<<20]; size_t n=fread(text,1,sizeof text,f); fclose(f);
    uint32_t claimed=(uint32_t)strtoul(argv[2],0,10);

    ledger_t L; memset(&L,0,sizeof L);
    static size_t starts[MAXA+1]; static const char *titles[MAXA]; static size_t tlen[MAXA];
    uint32_t na=0; size_t i;
    for (i=0;i<n;i++)                                   /* a record starts at "Article " on a line start */
        if ((i==0||text[i-1]=='\n') && n-i>8 && memcmp(text+i,"Article ",8)==0 && na<MAXA) starts[na++]=i;
    starts[na]=n;
    for (i=0;i<na;i++){
        size_t s=starts[i], e=starts[i+1];
        unsigned ph=(unsigned)strtoul((const char*)text+s+8,0,10);
        if (ph<64) L.per_phase[ph]++;
        const uint8_t *colon=memchr(text+s,':',e-s), *nl=memchr(text+s,'\n',e-s);
        titles[i]=(const char*)colon+2; tlen[i]=(size_t)(nl-colon-2);
        ledger_step(&L,text+s,e-s);
    }
    for (i=0;i<na;i++){ size_t j; for(j=i+1;j<na;j++)
        if (tlen[i]==tlen[j] && memcmp(titles[i],titles[j],tlen[i])==0){
            L.dup_pairs++; printf("dup   %.*s  (#%u, #%u)\n",(int)tlen[i],titles[i],(unsigned)i+1,(unsigned)j+1); } }
    L.D = (claimed>L.c?claimed-L.c:L.c-claimed) + L.dup_pairs;

    char hx[65]; hex(L.H,hx);
    uint32_t p, nph=0;
    for (p=0;p<64;p++) if (L.per_phase[p]){ nph++; printf("phase %2u  %u articles%s\n",(unsigned)p,(unsigned)L.per_phase[p],L.per_phase[p]!=8?"   <- not 8":""); }
    printf("c     %u articles (claimed %u)\n",(unsigned)L.c,(unsigned)claimed);
    printf("phases %u\n",(unsigned)nph);
    printf("D     %u (count gap %u + duplicate titles %u)\n",(unsigned)L.D,(unsigned)(L.D-L.dup_pairs),(unsigned)L.dup_pairs);
    printf("head  %s\n",hx);
    if (argc>3){
        int ok=strcmp(hx,argv[3])==0;
        printf("check %s\n", ok?"LIT  head matches":"DEAD head differs: the text changed");
        return ok?0:1;
    }
    return 0;
}
