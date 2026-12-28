#include <math.h>
/* x^.96 untuk 0..1, vektor (libmvec), selisih paling besar beberapa angka terakhir float */
void pangkat(float*restrict A,long N){
#pragma omp simd
  for(long i=0;i<N;i++)A[i]=powf(A[i],.96f);
}

/* warna air: pantulan R, kilau matahari di sekitar sxo */
void air3(const float*restrict R,const float*restrict nn,const float*restrict fr,const float*restrict wr,const float*restrict dl,const float*restrict lb,float ds,const float*restrict xs,float*restrict O,long h,long w){
  float e[w];
  for(long y=0;y<h;y++){const float*restrict r=R+y*w*3;const float*restrict q=nn+y*w;float*restrict o=O+y*w*3;float a=fr[y],b=1.f-a,L=1.f/lb[y];
#pragma omp simd
    for(long x=0;x<w;x++){float k=(q[x]-1.05f)*2.2f;k=k<0.f?0.f:k;k=k>1.f?1.f:k;e[x]=k*expf(-fabsf(xs[x]+ds)*L);}
    for(long x=0;x<w;x++){float k=e[x];o[3*x]=r[3*x]*a*wr[0]+dl[0]*b+k;o[3*x+1]=r[3*x+1]*a*wr[1]+dl[1]*b+k*.74f;o[3*x+2]=r[3*x+2]*a*wr[2]+dl[2]*b+k*.40f;}}}
/* goyangan rumput (film.rumput): koordinat asal tiap piksel */
void rumput(const float*restrict G,long sg,float t1,float t2,float amp,float s,float tx,float ty,long y0,float*restrict mx,float*restrict my,long h,long w){
  for(long y=0;y<h;y++){const float*restrict g=G+y*sg;float*restrict a=mx+y*w;float*restrict b=my+y*w;float Y=(float)(y+y0),q=Y*.01f;
#pragma omp simd
    for(long x=0;x<w;x++){float X=(float)(int)x,d=amp*(sinf(t1+X*.006f+g[x]*9.f)*.5f+sinf(t2+X*.013f+q)*.22f+g[x]*1.6f);a[x]=(X-tx+d)*s;b[x]=(Y-ty-fabsf(d)*.12f)*s;}}}
/* sentuhan akhir sekali jalan per baris: ((I+b*.62)*VG dijepit 0..1)^.96. B boleh kosong (nggak ada bagian terang) */
void akhir(const float*restrict I,const float*restrict B,const float*restrict V,float*restrict O,long h,long w,int kusam,float a,float b,float d){
  const float m[3]={1.04f*.45f*b,.93f*.45f*b,.88f*.45f*b};
  for(long y=0;y<h;y++){const float*restrict i=I+y*w*3;const float*restrict q=B?B+y*w*3:0;const float*restrict v=V+y*w;float*restrict o=O+y*w*3;
    if(q)for(long x=0;x<3*w;x++)o[x]=i[x]+q[x]*.62f; else for(long x=0;x<3*w;x++)o[x]=i[x];
    if(kusam)for(long x=0;x<w;x++){float r=o[3*x]*v[x],g=o[3*x+1]*v[x],u=o[3*x+2]*v[x],l=(r+g+u)/3.f;o[3*x]=(r*a+l*m[0])*d;o[3*x+1]=(g*a+l*m[1])*d;o[3*x+2]=(u*a+l*m[2])*d;}
    else for(long x=0;x<w;x++){o[3*x]*=v[x];o[3*x+1]*=v[x];o[3*x+2]*=v[x];}
#pragma omp simd
    for(long x=0;x<3*w;x++){float k=o[x];k=k<0.f?0.f:k;k=k>1.f?1.f:k;o[x]=powf(k,.96f);}}}
