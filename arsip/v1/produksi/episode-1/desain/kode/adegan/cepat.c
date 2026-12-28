/* Hitungan piksel untuk cepat.py. Rumusnya sama persis dengan versi numpy di film.py, panggung.py, dan adegan.
   Semua gambar float32. s_ = langkah baris dalam jumlah angka (bukan byte). */
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef float f; typedef long n;
#define R restrict
/* I = I*(1-a)+L ; L dan a dikali al dulu */
void timpa(const f*R B,n sb,const f*R L,n sl,f*R O,n so,n h,n w,f al){
  if(al==1.f) for(n y=0;y<h;y++){const f*R b=B+y*sb;const f*R l=L+y*sl;f*R o=O+y*so;
    for(n x=0;x<w;x++){f q=1.f-l[4*x+3];o[3*x]=b[3*x]*q+l[4*x];o[3*x+1]=b[3*x+1]*q+l[4*x+1];o[3*x+2]=b[3*x+2]*q+l[4*x+2];}}
  else for(n y=0;y<h;y++){const f*R b=B+y*sb;const f*R l=L+y*sl;f*R o=O+y*so;
    for(n x=0;x<w;x++){f q=1.f-l[4*x+3]*al;o[3*x]=b[3*x]*q+l[4*x]*al;o[3*x+1]=b[3*x+1]*q+l[4*x+1]*al;o[3*x+2]=b[3*x+2]*q+l[4*x+2]*al;}}}
void timpa_diri(f*R O,n so,const f*R L,n sl,n h,n w,f al){
  for(n y=0;y<h;y++){const f*R l=L+y*sl;f*R o=O+y*so;
    for(n x=0;x<w;x++){f a=l[4*x+3]*al,q=1.f-a;o[3*x]=o[3*x]*q+l[4*x]*al;o[3*x+1]=o[3*x+1]*q+l[4*x+1]*al;o[3*x+2]=o[3*x+2]*q+l[4*x+2]*al;}}}
/* lapisan uint8 pra-kali di atas gambar float. c: warna cahaya tetap (3), C: peta cahaya (3 per piksel) atau 0, T: topeng atau 0 */
void timpa8(f*R I,n si,const uint8_t*R L,n sl,n h,n w){
  const f k=255.f;
  for(n y=0;y<h;y++){const uint8_t*R l=L+y*sl;f*R o=I+y*si;
    for(n x=0;x<w;x++){f q=1.f-(f)l[4*x+3]/k;o[3*x]=o[3*x]*q+(f)l[4*x]/k;o[3*x+1]=o[3*x+1]*q+(f)l[4*x+1]/k;o[3*x+2]=o[3*x+2]*q+(f)l[4*x+2]/k;}}}
void timpa8c(f*R I,n si,const uint8_t*R L,n sl,const f*R T,n st,const f*R C,n sc,const f*R c,n h,n w){
  const f k=255.f; f t[w],u[3*w]; for(n x=0;x<w;x++)t[x]=1.f; if(!C)for(n x=0;x<w;x++){u[3*x]=c[0];u[3*x+1]=c[1];u[3*x+2]=c[2];}
  for(n y=0;y<h;y++){const uint8_t*R l=L+y*sl;f*R o=I+y*si;const f*R g=T?T+y*st:t;const f*R v=C?C+y*sc:u;
    for(n x=0;x<w;x++){f m=g[x],q=1.f-(f)l[4*x+3]/k*m;o[3*x]=o[3*x]*q+(f)l[4*x]/k*m*v[3*x];o[3*x+1]=o[3*x+1]*q+(f)l[4*x+1]/k*m*v[3*x+1];o[3*x+2]=o[3*x+2]*q+(f)l[4*x+2]/k*m*v[3*x+2];}}}
void dari8(const uint8_t*R L,n sl,f*R O,n so,n h,n w){const f k=255.f;for(n y=0;y<h;y++){const uint8_t*R l=L+y*sl;f*R o=O+y*so;for(n x=0;x<w;x++){o[3*x]=(f)l[4*x]/k;o[3*x+1]=(f)l[4*x+1]/k;o[3*x+2]=(f)l[4*x+2]/k;}}}
int baris_isi(const uint8_t*R L,n sl,n h,n w,int*R b){ /* baris dan kolom pertama/terakhir yang alfanya > 0 */
  n y0=-1,y1=-1,x0=w,x1=-1;
  for(n y=0;y<h;y++){const uint32_t*l=(const uint32_t*)(L+y*sl);uint32_t m=0;for(n x=0;x<w;x++)m|=l[x];if(!(m>>24))continue;if(y0<0)y0=y;y1=y;
    for(n x=0;x<x0;x++)if(l[x]>>24){x0=x;break;} for(n x=w-1;x>x1;x--)if(l[x]>>24){x1=x;break;}}
  b[0]=y0;b[1]=y1+1;b[2]=x0;b[3]=x1+1;return y0>=0;}
/* I*(1-q)+w*q , I+=q*w*k , I*=q */
void campur(const f*R I,n si,const f*R Q,n sq,const f*R w3,f*R O,n so,n h,n w){f a=w3[0],b=w3[1],c=w3[2];for(n y=0;y<h;y++){const f*R i=I+y*si;const f*R q=Q+y*sq;f*R o=O+y*so;for(n x=0;x<w;x++){f k=q[x],p=1.f-k;o[3*x]=i[3*x]*p+a*k;o[3*x+1]=i[3*x+1]*p+b*k;o[3*x+2]=i[3*x+2]*p+c*k;}}}
void tambah(f*R I,n si,const f*R Q,n sq,const f*R w3,f ku,n h,n w){f a=w3[0],b=w3[1],c=w3[2];for(n y=0;y<h;y++){f*R o=I+y*si;const f*R q=Q+y*sq;for(n x=0;x<w;x++){f k=q[x];o[3*x]+=k*a*ku;o[3*x+1]+=k*b*ku;o[3*x+2]+=k*c*ku;}}}
void kali(f*R I,n si,const f*R Q,n sq,n h,n w){for(n y=0;y<h;y++){f*R o=I+y*si;const f*R q=Q+y*sq;for(n x=0;x<w;x++){f k=q[x];o[3*x]*=k;o[3*x+1]*=k;o[3*x+2]*=k;}}}
/* I*k1*a + rata2(I)*b*k2 */
void rona(const f*R I,n si,f*R O,n so,const f*R a,const f*R b,f k1,f k2,n h,n w){for(n y=0;y<h;y++){const f*R i=I+y*si;f*R o=O+y*so;for(n x=0;x<w;x++){f r=i[3*x],g=i[3*x+1],u=i[3*x+2],l=(r+g+u)/3.f;o[3*x]=r*k1*a[0]+l*b[0]*k2;o[3*x+1]=g*k1*a[1]+l*b[1]*k2;o[3*x+2]=u*k1*a[2]+l*b[2]*k2;}}}
void u8(const f*R A,uint8_t*R O,n N){for(n i=0;i<N;i++){f v=A[i];v=v<0.f?0.f:v;v=v>1.f?1.f:v;O[i]=(uint8_t)(int)(v*255.f+.5f);}}
void jepit(const f*R A,f*R O,n N,f a,f b){for(n i=0;i<N;i++){f v=A[i];v=v<a?a:v;v=v>b?b:v;O[i]=v;}}
/* sentuhan akhir: (I+b*.62)*VG, dijepit 0..1 (pangkatnya di pangkat.c) */
void akhir1(const f*R I,const f*R B,const f*R V,f*R O,n N){for(n i=0;i<N;i++){f v=V[i];for(int c=0;c<3;c++){f x=(I[3*i+c]+B[3*i+c]*.62f)*v;x=x<0.f?0.f:x;O[3*i+c]=x>1.f?1.f:x;}}}
void akhir1k(const f*R I,const f*R B,const f*R V,f*R O,n N,f a,f b,f d){const f w[3]={1.04f,.93f,.88f};for(n i=0;i<N;i++){f v=V[i],r[3],l;for(int c=0;c<3;c++)r[c]=(I[3*i+c]+B[3*i+c]*.62f)*v;l=(r[0]+r[1]+r[2])/3.f;for(int c=0;c<3;c++){f x=(r[c]*a+l*w[c]*.45f*b)*d;x=x<0.f?0.f:x;O[3*i+c]=x>1.f?1.f:x;}}}
/* koordinat lapisan tempat (Tempat.lapis) sebelum angin, setengah ukuran */
void letak(const f*R Q,const f*R hx,const f*R hy,f tz,f cx,f cy,f ex,f ey,f*R mx,f*R my,n h,n w){for(n y=0;y<h;y++){f Y=hy[y],b=(Y-cy)*tz+ey;for(n x=0;x<w;x++){f q=Q[y*w+x],d=1.f-tz*q;d=d<.2f?.2f:d;f k=q/d;mx[y*w+x]=hx[x]-((hx[x]-cx)*tz-ex)*k;my[y*w+x]=Y-b*k;}}}
/* pencahayaan potongan tokoh, sama dengan panggung.lembar: a pra-kali 4 kanal, s: bayangan alfa yang digeser */
void cahaya4(const f*R a,const f*R s,const double*R gy,const double*R tt,const f*R rim,f kuat,f*R O,n h,n w){
  for(n y=0;y<h;y++){double g=gy[y];const f*R i=a+y*w*4;const f*R q=s?s+y*w:0;f*R o=O+y*w*4;
    for(n x=0;x<w;x++){f al=i[4*x+3];if(al<=0.f){o[4*x]=o[4*x+1]=o[4*x+2]=0;o[4*x+3]=al;continue;}
      f r=0;if(q){r=al*(1.f-q[x]);r=r<0.f?0.f:r;r=r>1.f?1.f:r;}
      for(int c=0;c<3;c++){double v=(double)i[4*x+c]*tt[3*x+c]*g+(double)(r*rim[c]*kuat);v=v<0.?0.:v;v=v>(double)al?(double)al:v;o[4*x+c]=(f)v;}o[4*x+3]=al;}}}
void prakali(const uint8_t*R L,n sl,f*R O,n h,n w){f t[256];for(int i=0;i<256;i++)t[i]=(f)i/255.f;for(n y=0;y<h;y++){const uint8_t*R l=L+y*sl;f*R o=O+y*w*4;for(n x=0;x<w;x++){f a=t[l[4*x+3]];o[4*x]=t[l[4*x+2]]*a;o[4*x+1]=t[l[4*x+1]]*a;o[4*x+2]=t[l[4*x]]*a;o[4*x+3]=a;}}}
int batas4(const f*R L,n sl,n h,n w,int*R b){n y0=-1,y1=-1,x0=w,x1=-1;for(n y=0;y<h;y++){const f*l=L+y*sl;n p=-1,q=-1;for(n x=0;x<w;x++)if(l[4*x+3]>0.f){p=x;break;}if(p<0)continue;for(n x=w-1;x>=0;x--)if(l[4*x+3]>0.f){q=x;break;}if(y0<0)y0=y;y1=y;if(p<x0)x0=p;if(q>x1)x1=q;}b[0]=y0;b[1]=y1+1;b[2]=x0;b[3]=x1+1;return y0>=0;}

static inline f mod1k(f x){f r=x-1024.f*floorf(x/1024.f);return r>=1024.f?0.f:r;}
void air1(const f*R xs,const f*R k1,const f*R v0,f t7,f t17,f t21,f t13,f*R u,f*R v,f*R u2,f*R v2,n h,n w){for(n y=0;y<h;y++){f*R a=u+y*w;f*R b=v+y*w;f*R c=u2+y*w;f*R d=v2+y*w;f k=k1[y],vv=mod1k(v0[y]+t17),vw=mod1k(vv*1.7f+t13);for(n x=0;x<w;x++){f q=mod1k(xs[x]*k+t7);a[x]=q;b[x]=vv;c[x]=mod1k(q*1.3f-t21);d[x]=vw;}}}
void air2(const f*R a,const f*R b,const f*R ka,const f*R xs,f dasar,f*R mx,f*R my,f*R nn,n h,n w){f ww=w/2;for(n y=0;y<h;y++){f k=ka[y],g=3.f+9.f*k,d=dasar-((f)y+2.f);for(n x=0;x<w;x++){n i=y*w+x;f p=a[i],q=b[i],r=p*.62f+q*.38f,m=d+r*g;nn[i]=r;m=m<0.f?0.f:m;my[i]=m>dasar?dasar:m;mx[i]=xs[x]+ww+(p*2.5f+q*1.5f)*k;}}}
