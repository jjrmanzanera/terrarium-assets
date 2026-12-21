// Orthographic 2:1 isometric ray caster for pixel art. gcc -O3 -march=native -ffast-math -shared -fPIC
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct {float a[3],e1[3],e2[3],n[3];int type,mat,id;float col[3],p[4];} Prim; // type 0 tri, 1 sphere(a=c,p0=r,p1=zscale)
typedef struct {float d[3],u[3],v[3];float x0,y0,cs;int nx,ny;int*start,*list;} Acc;
static Prim*P;static int N;static Acc A[6];
static const float SUN[3]={-0.553f,0.427f,0.715f};
static float dot(const float*a,const float*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void cross(const float*a,const float*b,float*o){o[0]=a[1]*b[2]-a[2]*b[1];o[1]=a[2]*b[0]-a[0]*b[2];o[2]=a[0]*b[1]-a[1]*b[0];}
static void norm(float*a){float l=1.f/sqrtf(dot(a,a)+1e-20f);a[0]*=l;a[1]*=l;a[2]*=l;}
static unsigned H(int x,int y,int s){unsigned h=x*374761393u+y*668265263u+s*2147483647u*3u+s*97u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static float R(int x,int y,int s){return (H(x,y,s)&0xffff)/65535.f;}
static float sm(float t){return t*t*(3-2*t);}
static float vn(float x,float y,int s){int i=floorf(x),j=floorf(y);float a=sm(x-i),b=sm(y-j);return (R(i,j,s)*(1-a)+R(i+1,j,s)*a)*(1-b)+(R(i,j+1,s)*(1-a)+R(i+1,j+1,s)*a)*b;}
static float fbm(float x,float y,int s){return .5f*vn(x,y,s)+.3f*vn(x*2.1f,y*2.1f,s+1)+.2f*vn(x*4.3f,y*4.3f,s+2);}
static void build(Acc*c,const float*d){
  memcpy(c->d,d,12);norm(c->d);float up[3]={0,0,1};if(fabsf(c->d[2])>.95f){up[0]=1;up[2]=0;}
  cross(up,c->d,c->u);norm(c->u);cross(c->d,c->u,c->v);c->cs=6;
  float mnx=1e9,mny=1e9,mxx=-1e9,mxy=-1e9;float(*bb)[4]=malloc(sizeof(float)*4*(N+1));
  for(int i=0;i<N;i++){Prim*p=P+i;float b[4]={1e9,1e9,-1e9,-1e9};
    if(p->type==0)for(int k=0;k<3;k++){float q[3];for(int j=0;j<3;j++)q[j]=p->a[j]+(k==1?p->e1[j]:k==2?p->e2[j]:0);float x=dot(q,c->u),y=dot(q,c->v);if(x<b[0])b[0]=x;if(y<b[1])b[1]=y;if(x>b[2])b[2]=x;if(y>b[3])b[3]=y;}
    else{float r=p->p[0]*fmaxf(1,p->p[1]),x=dot(p->a,c->u),y=dot(p->a,c->v);b[0]=x-r;b[1]=y-r;b[2]=x+r;b[3]=y+r;}
    memcpy(bb[i],b,16);if(b[0]<mnx)mnx=b[0];if(b[1]<mny)mny=b[1];if(b[2]>mxx)mxx=b[2];if(b[3]>mxy)mxy=b[3];}
  if(!N){mnx=mny=0;mxx=mxy=1;}
  c->x0=mnx;c->y0=mny;c->nx=(mxx-mnx)/c->cs+1;c->ny=(mxy-mny)/c->cs+1;int nc=c->nx*c->ny;
  int*cnt=calloc(nc+1,sizeof(int)),*fill=0;c->start=calloc(nc+2,sizeof(int));c->list=0;
  for(int pass=0;pass<2;pass++){if(pass){for(int i=0;i<nc;i++)c->start[i+1]=c->start[i]+cnt[i];c->list=malloc(sizeof(int)*(c->start[nc]+1));fill=malloc(sizeof(int)*(nc+1));memcpy(fill,c->start,sizeof(int)*(nc+1));}
    for(int i=0;i<N;i++){int xa=(bb[i][0]-mnx)/c->cs,xb=(bb[i][2]-mnx)/c->cs,ya=(bb[i][1]-mny)/c->cs,yb=(bb[i][3]-mny)/c->cs;if(xb>=c->nx)xb=c->nx-1;if(yb>=c->ny)yb=c->ny-1;
      for(int y=ya;y<=yb;y++)for(int x=xa;x<=xb;x++){int k=y*c->nx+x;if(!pass)cnt[k]++;else c->list[fill[k]++]=i;}}
  }free(cnt);free(fill);free(bb);}
// farthest=1: greatest t (nearest to camera, d points to camera). else any hit in (mn,mx)
static int trace(Acc*c,const float*o,float mn,float mx,int any,float*tb,int skip){
  float x=dot(o,c->u),y=dot(o,c->v);int i=(int)floorf((x-c->x0)/c->cs),j=(int)floorf((y-c->y0)/c->cs);if(i<0||j<0||i>=c->nx||j>=c->ny)return -1;
  int k=j*c->nx+i,best=-1;float bt=mn;
  for(int q=c->start[k];q<c->start[k+1];q++){int id=c->list[q];if(id==skip)continue;Prim*p=P+id;float t;
    if(p->type==0){float h[3];cross(c->d,p->e2,h);float a=dot(p->e1,h);if(fabsf(a)<1e-7f)continue;float f=1/a,s[3]={o[0]-p->a[0],o[1]-p->a[1],o[2]-p->a[2]};float u=f*dot(s,h);if(u<-1e-4f||u>1.0001f)continue;float qv[3];cross(s,p->e1,qv);float v=f*dot(c->d,qv);if(v<-1e-4f||u+v>1.0001f)continue;t=f*dot(p->e2,qv);}
    else{float zs=1/p->p[1];float s[3]={o[0]-p->a[0],o[1]-p->a[1],(o[2]-p->a[2])*zs},d[3]={c->d[0],c->d[1],c->d[2]*zs};float a=dot(d,d),b=dot(s,d),cc=dot(s,s)-p->p[0]*p->p[0],D=b*b-a*cc;if(D<0)continue;t=(-b+sqrtf(D))/a;if(any&&(t>mx))t=(-b-sqrtf(D))/a;}
    if(t<=mn||t>=mx)continue;if(any){return id;}if(t>bt){bt=t;best=id;}}
  *tb=bt;return best;}
// ---- textures. returns color multiplier applied; may replace col
enum{FLAT,TILE,THATCH,STONE,PLANK,LOG,PLASTER,COBBLE,DIRT,CROP,LEAF,WATER,WIN,GRASS,ROCK,SLATE,CLOTH,GOLD,BRICK,FIRE,SHEEP};
static void tex(int m,const float*p,const float*n,float*c,float*em,int night,int s){
  float T[3],B[3],Z[3]={0,0,1};float u,v;if(n[2]>.93f){u=p[0];v=p[1];}else{cross(Z,n,T);norm(T);cross(n,T,B);u=dot(p,T);v=dot(p,B);}
  float k=1;*em=0;int iu=floorf(u),iv=floorf(v);
  switch(m){
   case FLAT:case GOLD:k=.96f+.08f*R(iu,iv,s);break;
   case TILE:case SLATE:{float rh=m==TILE?3.f:3.4f;int r=floorf(v/rh);float fv=v-r*rh;float uu=u+(r&1)*1.5f;int cc=floorf(uu/3.f);float fu=uu-cc*3;k=.86f+.26f*R(cc,r,s);if(fv<1.f)k*=.74f;else if(fv>2.f)k*=1.1f;if(fu<1.f&&fv<2.2f)k*=.9f;break;}
   case THATCH:{k=.8f+.4f*vn(u*.9f,v*.22f,s);int r=floorf(v/5.f);if(v-r*5<1)k*=.78f;break;}
   case STONE:{int r=floorf(v/4.f);float uu=u+(r&1)*3.5f;int cc=floorf(uu/7.f);float fu=uu-cc*7,fv=v-r*4;k=.86f+.24f*R(cc,r,s);if(fu<1||fv<1)k*=.8f;else if(fv>3)k*=1.08f;break;}
   case BRICK:{int r=floorf(v/2.f);float uu=u+(r&1)*2;int cc=floorf(uu/4.f);k=.85f+.25f*R(cc,r,s);if(v-r*2<.6f)k*=.88f;break;}
   case PLANK:{int cc=floorf(u/3.f);float fu=u-cc*3;k=.84f+.26f*R(cc,0,s);if(fu<1)k*=.74f;k*=.95f+.1f*R(iu,iv/3,s);break;}
   case LOG:{int r=floorf(v/3.f);float fv=v-r*3;k=.88f+.16f*R(r,3,s);if(fv<1)k*=.62f;else if(fv>2)k*=1.12f;break;}
   case PLASTER:k=.95f+.09f*vn(u*.35f,v*.35f,s)-(R(iu,iv,s)>.93f?.07f:0);break;
   case COBBLE:{int r=floorf(p[1]/3.f);float uu=p[0]+(r&1)*2;int cc=floorf(uu/4.f);k=.84f+.28f*R(cc,r,s);if(uu-cc*4<1||p[1]-r*3<1)k*=.84f;break;}
   case DIRT:k=.88f+.2f*vn(p[0]*.3f,p[1]*.3f,s)-(R(iu,iv,s)>.94f?.12f:0);break;
   case CROP:{float q=p[1]/4.f;int r=floorf(q);float f=p[1]-r*4;k=.8f+.3f*R(iu,r,s);if(f<1.2f)k*=.62f;else if(f>3)k*=1.12f;break;}
   case LEAF:{float q=vn(p[0]*.55f+p[2]*.3f,p[1]*.55f-p[2]*.4f,s);k=q>.6f?1.2f:q>.38f?1.f:.78f;break;}
   case WATER:{float q=vn(p[0]*.12f-p[1]*.05f,p[1]*.5f+p[0]*.1f,s);k=.92f+.1f*q;if(q>.8f)k=1.22f;break;}
   case GRASS:{float q=fbm(p[0]*.06f,p[1]*.06f,s);k=.86f+.26f*q;k=floorf(k*22)/22;float r=R(iu,iv,s);if(r>.955f)k*=1.13f;else if(r<.05f)k*=.88f;break;}
   case ROCK:{float q=fbm(p[0]*.13f+p[2]*.07f,p[1]*.13f-p[2]*.1f,s);k=.7f+.6f*q;k=floorf(k*9)/9;break;}
   case CLOTH:{int cc=floorf(u/3.f);if(cc&1){c[0]=.93f;c[1]=.89f;c[2]=.8f;}k=1;break;}
   case SHEEP:k=.9f+.2f*R(iu,iv,s);break;
   case WIN:if(night){*em=1;}else k=.9f+.35f*(R(iu,iv,5)>.6f);break;
   case FIRE:*em=1;break;}
  c[0]*=k;c[1]*=k;c[2]*=k;}
// terrain
static float seg(float px,float py,const float*L,int n,float*al){float b=1e9;for(int i=0;i<n-1;i++){float ax=L[i*2],ay=L[i*2+1],dx=L[i*2+2]-ax,dy=L[i*2+3]-ay;float t=((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy);t=t<0?0:t>1?1:t;float ex=px-ax-t*dx,ey=(py-ay-t*dy)*2;float d=sqrtf(ex*ex+ey*ey);if(d<b){b=d;if(al)*al=i+t;}}return b;}
static float RIV[40];static int NR;static float ROAD[40][24];static int RN[40],NRD;static float RW[40];
void setriver(const float*p,int n){memcpy(RIV,p,n*8);NR=n;}
void setroads(int n){NRD=n;}
void setroad(int i,const float*p,int n,float w){memcpy(ROAD[i],p,n*8);RN[i]=n;RW[i]=w;}
static float riverd(float x,float y){float sx=x-y,sy=(x+y)*.5f;return seg(sx,sy,RIV,NR,0)+3.f*(vn(sx*.09f,sy*.13f,3)-.5f);}
static float PK[16][5];static int NPK;void setpeaks(const float*p,int n){memcpy(PK,p,n*20);NPK=n;}
static float hgt(float x,float y){
  float sx=x-y,sy=(x+y)*.5f,h=0;
  for(int i=0;i<NPK;i++){float dx=(sx-PK[i][0])/PK[i][2],dy=(sy-PK[i][1])/PK[i][3];float d=sqrtf(dx*dx+dy*dy);d+=.42f*(fbm(sx*.035f+i*7,sy*.08f,11+i)-.5f)+.16f*(fabsf(vn(sx*.12f,sy*.25f,31)-.5f));if(d<1){float g=(1-d);h=fmaxf(h,PK[i][4]*(PK[i][4]>26?powf(g,1.15f):sm(g)));}}
  float r=riverd(x,y);if(r<13){float q=r<8?1:(13-r)/5;h=h*(1-q)-3.f*q;}
  return h;}
// main. mode bits: 1 night, 2 snow, 4 terrain. season 0..3. lights: x,y,z,r,cr,cg,cb
void render(const Prim*prims,int n,int W,int HH,int x0,int y0,int mode,int season,int camino,const float*lt,int nl,unsigned char*out){
  P=(Prim*)prims;N=n;int night=mode&1,snow=mode&2,ter=mode&4;
  for(int i=0;i<N;i++)if(!P[i].type){cross(P[i].e1,P[i].e2,P[i].n);norm(P[i].n);if(P[i].n[0]+P[i].n[1]+P[i].n[2]<0)for(int k=0;k<3;k++)P[i].n[k]*=-1;}
  float V[3]={1,1,1};build(A,V);build(A+1,SUN);float ao[4][3]={{.8f,.1f,.6f},{-.6f,-.6f,.55f},{.1f,.8f,.6f},{-.3f,.2f,.93f}};for(int i=0;i<4;i++)build(A+2+i,ao[i]);
  float rt3=sqrtf(3);float*D=malloc(sizeof(float)*W*HH);int*I=malloc(sizeof(int)*W*HH);float*C=calloc(W*HH*4,sizeof(float));
  static const float GR[4][3]={{.40f,.60f,.27f},{.45f,.60f,.25f},{.62f,.56f,.27f},{.90f,.93f,.97f}};
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<HH;j++)for(int i=0;i<W;i++){
    float sx=i+x0+.5f,sy=j+y0+.5f;float o[3]={sy+sx*.5f,sy-sx*.5f,0};float t;int id=trace(A,o,-400,900,0,&t,-1);float tt=id>=0?t/rt3:-999;
    float*c=C+(j*W+i)*4;int q=j*W+i;I[q]=-1;D[q]=-999;float p[3],nn[3],col[3],em=0;int m=-1;float emc[3];int s=7;
    if(ter){float hit=-999;float last=1;int found=0;for(float z=95;z>-6;z-=.4f){float h=hgt(o[0]+z,o[1]+z);if((o[0]+z+o[1]+z)*.5f<28)h=-99;if(h>=z){hit=z;found=1;break;}}
      if(found&&hit>tt){tt=hit;p[0]=o[0]+hit;p[1]=o[1]+hit;p[2]=hit;float e=1.2f;float hx=hgt(p[0]+e,p[1])-hgt(p[0]-e,p[1]),hy=hgt(p[0],p[1]+e)-hgt(p[0],p[1]-e);nn[0]=-hx;nn[1]=-hy;nn[2]=2*e;norm(nn);
        float px=p[0]-p[1],py=(p[0]+p[1])*.5f;float r=riverd(p[0],p[1]);id=-2;m=GRASS;for(int k=0;k<3;k++)col[k]=GR[season][k];
        if(hit>9||nn[2]<.62f){m=ROCK;col[0]=.56f;col[1]=.54f;col[2]=.55f;if(hit<30&&nn[2]>.72f&&season!=3){m=GRASS;for(int k=0;k<3;k++)col[k]=GR[season][k]*.86f;}
          float sl=(season==3?6:season==0?40:season==2?44:52)+12*(vn(px*.12f,py*.2f,9)-.5f);if(hit>sl&&nn[2]>.35f){m=FLAT;col[0]=.92f;col[1]=.95f;col[2]=1;}}
        if(r<13&&hit<1){if(hit<-2.2f){m=WATER;if(season==3){col[0]=.44f;col[1]=.62f;col[2]=.74f;}else{col[0]=.22f;col[1]=.47f;col[2]=.66f;}if(r>6){col[0]*=1.18f;col[1]*=1.14f;col[2]*=1.06f;}nn[0]=nn[1]=0;nn[2]=1;}else if(season!=3||hit<-1){m=DIRT;col[0]=.72f;col[1]=.62f;col[2]=.42f;}}
        else if(m==GRASS&&hit<6){for(int k=0;k<NRD;k++){if(camino==0&&k!=0&&k!=5)continue;float al,d=seg(px,py,ROAD[k],RN[k],&al)+1.6f*(vn(px*.2f,py*.3f,17)-.5f)*(camino<2);float w=RW[k]*(camino==0?.5f:camino==1?.85f:1.f);if(d<w){m=camino>=2?COBBLE:DIRT;if(camino>=2){col[0]=camino==3?.74f:.62f;col[1]=camino==3?.70f:.58f;col[2]=camino==3?.62f:.52f;}else{col[0]=.66f;col[1]=.53f;col[2]=.35f;}if(season==3&&camino<3){col[0]=.6f*col[0]+.36f;col[1]=.6f*col[1]+.37f;col[2]=.6f*col[2]+.4f;}}
             else if(d<w+1.5f&&m==GRASS){for(int kk=0;kk<3;kk++)col[kk]*=.88f;}}
          if(m==GRASS&&season==0){float f=R(floorf(px),floorf(py),77);float g=vn(px*.06f,py*.1f,78);if(f>.965f&&g>.5f){m=FLAT;int w=H(floorf(px),floorf(py),79)%4;static const float FC[4][3]={{.95f,.55f,.65f},{.98f,.88f,.4f},{.95f,.95f,.98f},{.7f,.55f,.9f}};memcpy(col,FC[w],12);}}
          if(m==GRASS&&season==2){float f=R(floorf(px),floorf(py),77);if(f>.965f){m=FLAT;col[0]=.8f;col[1]=.42f;col[2]=.18f;}}}
      }}
    if(m<0&&id>=0){Prim*pr=P+id;m=pr->mat;memcpy(col,pr->col,12);p[0]=o[0]+tt;p[1]=o[1]+tt;p[2]=tt;s=pr->id&1023;
      if(pr->type==0)memcpy(nn,pr->n,12);else{nn[0]=p[0]-pr->a[0];nn[1]=p[1]-pr->a[1];nn[2]=(p[2]-pr->a[2])/(pr->p[1]*pr->p[1]);norm(nn);}
      if(m==LEAF&&pr->type==1){float w=.55f;nn[0]+=w*(R(floorf(p[0]*.6f),floorf(p[2]*.6f),s)-.5f);nn[1]+=w*(R(floorf(p[1]*.6f),floorf(p[2]*.6f),s+1)-.5f);norm(nn);}
      memcpy(emc,pr->col,12);}
    float shp[3];int catcher=0;
    if(m<0){if(ter)continue;catcher=1;p[0]=o[0];p[1]=o[1];p[2]=0;nn[0]=nn[1]=0;nn[2]=1;}
    int skip=id>=0?id:-1;float dummy;float so[3]={p[0]+nn[0]*.35f,p[1]+nn[1]*.35f,p[2]+nn[2]*.35f};
    int sh=trace(A+1,so,.05f,400,1,&dummy,skip)>=0;
    if(ter&&!sh&&p[2]<60){for(float w=3;w<70;w+=3){float z=so[2]+SUN[2]*w;if(z>75)break;if(hgt(so[0]+SUN[0]*w,so[1]+SUN[1]*w)>z+.8f){sh=1;break;}}}
    float occ=0;for(int k=0;k<4;k++)if(trace(A+2+k,so,.05f,k==3?9:7,1,&dummy,skip)>=0)occ+=.25f;
    float L[3]={0,0,0};if(night)for(int k=0;k<nl;k++){const float*l=lt+k*7;float d[3]={l[0]-p[0],l[1]-p[1],l[2]-p[2]};float r=sqrtf(dot(d,d));if(r<l[3]){norm(d);float g=1-r/l[3];g=g*g*(.45f+.55f*fmaxf(0,dot(d,nn)+.15f));for(int e=0;e<3;e++)L[e]+=l[4+e]*g;}}
    if(catcher){if(night){float g=L[0];if(g>.06f){float a=fminf(.62f,g*.62f);a=floorf(a*7+.5f)/7;c[0]=1;c[1]=.66f;c[2]=.3f;c[3]=a*.75f;if(c[3]>0){I[q]=-3;continue;}}if(occ>=.5f){c[0]=.02f;c[1]=.03f;c[2]=.1f;c[3]=.3f;I[q]=-3;}continue;}
      if(sh){c[0]=.08f;c[1]=.09f;c[2]=.2f;c[3]=.38f;I[q]=-3;}else if(occ>=.5f){c[0]=.08f;c[1]=.09f;c[2]=.2f;c[3]=.18f;I[q]=-3;}continue;}
    if(snow&&m!=WIN&&m!=FIRE&&m!=WATER&&m!=CLOTH&&m!=SHEEP&&nn[2]>.4f&&!(ter&&id==-2)){float th=nn[2]>.9f?.16f:.36f;float q2=vn(p[0]*.35f,p[1]*.35f,s+9);if(m==LEAF)th=.42f;if(m==COBBLE||m==DIRT)th=.4f;if(q2>th){m=FLAT;col[0]=.92f;col[1]=.95f;col[2]=1.f;}}
    tex(m,p,nn,col,&em,night,s);
    float nd=dot(nn,SUN);if(nd<0)nd=0;if(sh)nd=0;if(m==WATER)nd=nd*.5f+.3f;
    float a=(1-.5f*occ)*(.78f+.22f*nn[2]);
    if(em>0){if(m==WIN){c[0]=1;c[1]=.80f+.12f*R(i,j,3);c[2]=.42f;}else{c[0]=1;c[1]=.72f;c[2]=.3f;}c[3]=1;I[q]=id;D[q]=tt;continue;}
    if(!night){float l=a*.66f+nd*.72f;l=floorf(l*11+.5f)/11;float w=l>1?1:l;
      c[0]=col[0]*l*(.90f+.14f*w);c[1]=col[1]*l*(.93f+.06f*w);c[2]=col[2]*l*(1.18f-.22f*w);}
    else{float l=a*.44f+nd*.30f;if(snow)l*=.8f;l=floorf(l*16+.5f)/16;c[0]=col[0]*(l*.58f+L[0]);c[1]=col[1]*(l*.74f+L[1]);c[2]=col[2]*(l*1.28f+.015f+L[2]);}
    c[3]=1;I[q]=id;D[q]=tt;}
  // outlines
  float*E=malloc(sizeof(float)*W*HH*4);memcpy(E,C,sizeof(float)*W*HH*4);
  for(int j=0;j<HH;j++)for(int i=0;i<W;i++){int q=j*W+i;if(I[q]<0)continue;Prim*pr=P+I[q];if(pr->mat==WIN||pr->mat==FIRE)continue;float k=1;int nb[4][2]={{i-1,j},{i+1,j},{i,j+1},{i,j-1}};
    for(int e=0;e<4;e++){int a=nb[e][0],b=nb[e][1];if(a<0||b<0||a>=W||b>=HH)continue;int r=b*W+a;if(I[r]==-1||I[r]==-3||I[r]==-2){float df=D[q]-(I[r]==-2?D[r]:0);if(I[r]!=-2||df>1.2f)k=fminf(k,e==2?.62f:e==3?.8f:.58f);}
      else if(D[q]-D[r]>5&&e!=2)k=fminf(k,.74f);}
    if(k<1){E[q*4]*=k*.96f;E[q*4+1]*=k*.94f;E[q*4+2]*=k*1.12f;}}
  for(int q=0;q<W*HH;q++){for(int k=0;k<3;k++){float v=E[q*4+k];v=v<0?0:v>1?1:v;out[q*4+k]=(int)(v*42+.5f)*255/42;}out[q*4+3]=E[q*4+3]*255+.5f;}
  for(int i=0;i<6;i++){free(A[i].start);free(A[i].list);}free(D);free(I);free(C);free(E);}
int primsize(){return sizeof(Prim);}
