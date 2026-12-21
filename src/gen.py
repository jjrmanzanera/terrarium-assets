import os,sys,zlib,struct,itertools,json,shutil,time
from multiprocessing import Pool
from bg import *
ST={}
for i,g in enumerate(("cabana lenador huerto pozo cantera almacen casasA","camino granja molino panaderia establo carpinteria herreria casasM mina fundicion","puente mercado posada iglesia ayuntamiento casasP taller telar muralla","torres cuartel biblioteca gremios acueducto plaza hospital jardines","castillo palacio catedral puerto embajada academia","monumento maravilla")):
    for k in g.split(): ST[k]=i+1
NEED={2:"lenador huerto pozo cantera almacen casasA",3:"granja molino panaderia establo carpinteria herreria casasM",4:"mercado iglesia ayuntamiento posada casasP taller",5:"muralla biblioteca gremios plaza hospital",6:"castillo catedral academia palacio"}
def minst(k,p):
    if k=='cabana': return (1,1,2,4)[p-1]
    return min(6,ST[k]+(0,1,3)[p-1])
LAY=[sorted([k for k in PAR if PAR[k][0]==l],key=lambda k:(k in('muralla','torres'),PAR[k][2],PAR[k][1])) for l in range(7)]
def ok(ks,ps):
    s=max([minst(k,p) for k,p in zip(ks,ps) if p]+[1])
    must={k for q in range(2,s+1) for k in NEED[q].split()}
    if 'torres' in ks and ps[ks.index('torres')] and ps[ks.index('muralla')]<2: return False
    return all(p or k not in must for k,p in zip(ks,ps))
def png(idx,pal,tr,fn,s=3):
    h,w=idx.shape;big=np.repeat(idx,s,1);rows=bytearray()
    for y in range(h):
        r=big[y].tobytes();rows+=b'\0'+r;
        for _ in range(s-1): rows+=b'\2'+bytes(w*s)
    ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w*s,h*s,8,3,0,0,0))+ch(b'PLTE',bytes(pal))+(ch(b'tRNS',bytes(tr)) if tr is not None else b'')+ch(b'IDAT',zlib.compress(bytes(rows),9))+ch(b'IEND',b''))
OUT='/home/claude/art/out'
VAR=[('d',0),('n',1),('s',2),('m',3)] # day, night, snow day, snow night
def layer(a):
    l,(v,mode)=a;ks=LAY[l];S={};
    for k in ks:
        for p in range(1,PAR[k][3]+1): S[k,p]=run(make(k,p),mode)
    al=np.max([run(make(k,p),mm)[...,3] for mm in range(4) for k,p in S],0);ys,xs=np.where(al>0);x0,x1,y0,y1=max(0,xs.min()),xs.max()+1,ys.min(),ys.max()+1
    px=np.concatenate([s[s[...,3]==255][:,:3] for s in S.values()]);u=px[np.random.RandomState(1).permutation(len(px))]
    n=int(len(u)**.5);q=Image.fromarray(u[:n*n].reshape(n,n,3)).quantize(228,method=0,kmeans=4,dither=0);pal=np.array(q.getpalette()[:228*3],'f4').reshape(-1,3)
    tl=sorted({tuple(c) for s in S.values() for c in s[(s[...,3]>0)&(s[...,3]<255)]});assert len(tl)<=27,(len(tl),tl)
    full=np.vstack([[[0,0,0]],[t[:3] for t in tl] if tl else np.zeros((0,3)),pal]).astype('u1');tr=[0]+[t[3] for t in tl]+[255]*len(pal);off=1+len(tl)
    I={}
    for key,s in S.items():
        s=s[y0:y1,x0:x1];o=np.zeros(s.shape[:2],'u1');f=s[...,3]==255;c=s[f][:,:3].astype('f4')
        o[f]=np.concatenate([((c[i:i+4000,None]-pal[None])**2*(.3,.5,.2)).sum(-1).argmin(1) for i in range(0,len(c),4000)] or [np.zeros(0)])+off
        for i,t in enumerate(tl): o[(s==t).all(-1)]=i+1
        I[key]=o
    d=f'{OUT}/{v}/{l}';os.makedirs(d,exist_ok=True);n=0
    for ps in itertools.product(*[range(1 if k=='cabana' else 0,PAR[k][3]+1) for k in ks]):
        if not any(ps) or not ok(ks,ps): continue
        im=np.zeros((y1-y0,x1-x0),'u1')
        for k,p in zip(ks,ps):
            if p: o=I[k,p];m=(o>=off)|((o>0)&(im==0));im[m]=o[m]
        png(im,full.tobytes(),tr,f'{d}/{"".join(map(str,ps))}.png');n+=1
    return l,v,n,[int(x0),int(y0),int(x1-x0),int(y1-y0)]
def bgs():
    r=[]
    for c in range(4):
        for p in range(3):
            for a in range(2):
                st=[1]+([2,3] if c>=1 else []);
                if (p and c<1) or (p==2 and c<2) or (a and (c<2 or p<1)): continue
                if c==3 and p<1: continue
                r+=[(c,p,a,s,n) for s in range(4) for n in range(2)]
    return r
def bgone(t):
    c,p,a,s,n=t;im=scene(*t);q=Image.fromarray(im[...,:3]).quantize(256,method=0,kmeans=3,dither=0);v='dnsm'[n+(2 if s==3 else 0)]
    d=f'{OUT}/{v}/b';os.makedirs(d,exist_ok=True);png(np.array(q),np.array(q.getpalette()[:768],'u1').tobytes(),None,f'{d}/{c}{p}{a}{s}.png');return 1
def icon(kp):
    k,p=kp;_,sx,sy,_=PAR[k];x0,y0,w,h=(sx-46,sy-90,92,120) if k not in('muralla','torres') else (100,170,60,92) if k=='muralla' else (4,170,60,94)
    a=run(make(k,p),0,w=w,h=h,x0=x0,y0=y0);ys,xs=np.where(a[...,3]==255);N=56
    if ys.max()-ys.min()>52 or(k not in('muralla','torres') and xs.max()-xs.min()>55): N=84
    cx=(xs.min()+xs.max())//2;b=ys.max()+1;o=np.zeros((N,N,4),'u1')
    if k in('muralla','torres'): cx=32
    for y in range(N):
        for x in range(N):
            Y=b-N+1+y;X=cx-N//2+x
            if 0<=Y<h and 0<=X<w and a[Y,X,3]==255: o[y,x]=a[Y,X]
    os.makedirs(f'{OUT}/d/i',exist_ok=True);Image.fromarray(o).resize((168,168),0).save(f'{OUT}/d/i/{k}{p}.png')
def infra(k,p,crop,args):
    im=scene(*args)[crop[1]:crop[1]+56,crop[0]:crop[0]+56];Image.fromarray(im[...,:3]).resize((168,168),0).save(f'{OUT}/d/i/{k}{p}.png')
def icons():
    for k in PAR:
        for p in range(1,PAR[k][3]+1): icon((k,p))
    infra('camino',1,(90,196),(1,0,0,1,0));infra('camino',2,(90,196),(2,1,0,1,0));infra('camino',3,(90,196),(3,1,0,1,0));infra('puente',1,(256,140),(1,1,0,1,0));infra('puente',2,(256,136),(2,2,0,1,0));infra('acueducto',1,(6,54),(2,1,1,1,0))
if __name__=='__main__':
    os.environ['OMP_NUM_THREADS']='1'
    shutil.rmtree(OUT,ignore_errors=True);t=time.time();meta={'L':LAY,'R':{}}
    B=bgs();print(len(B),'bg')
    with Pool(2) as P:
        for l,v,n,r in P.imap_unordered(layer,[(l,v) for l in range(7) for v in VAR]):
            old=meta['R'].get(l);meta['R'][l]=r if not old else old;meta.setdefault('n',{})[f'{l}{v}']=n;assert old in(None,r),(l,v,r,old)
        print(meta,time.time()-t,flush=True)
        P.map(bgone,B);
    icons()
    json.dump(meta,open('meta.json','w'));print(time.time()-t)
