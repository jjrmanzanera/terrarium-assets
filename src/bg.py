from build import *
from PIL import Image
import random
RIVER=[(352,72),(326,88),(303,106),(289,130),(284,158),(287,186),(296,212),(306,238),(316,275)]
PEAKS=[(40,64,92,40,52),(118,58,84,34,46),(196,62,96,36,60),(286,56,90,34,50),(330,80,46,24,30),(4,82,44,24,24),(338,128,30,26,13),(160,70,60,22,30)]
def rv(sx,sy):
    b=1e9
    for (ax,ay),(bx,by) in zip(RIVER,RIVER[1:]):
        dx,dy=bx-ax,by-ay;t=max(0,min(1,((sx-ax)*dx+(sy-ay)*dy)/(dx*dx+dy*dy)));b=min(b,math.hypot(sx-ax-t*dx,2*(sy-ay-t*dy)))
    return b
ROADS=[([(132,262),(132,244),(128,216),(113,216),(87,197)],7),([(128,216),(178,216),(228,214)],5),([(128,216),(76,214),(24,214)],5),
([(87,197),(100,176),(128,176),(178,176),(206,176),(250,172)],6),([(100,176),(48,176),(8,176)],5),([(100,176),(74,157),(64,136),(30,116),(4,118)],5),
([(178,176),(204,157),(152,157),(140,126)],6),([(204,157),(240,138),(206,118)],5),([(250,172),(262,158),(304,172),(346,186)],6),([(178,216),(166,196),(206,196),(206,176)],5),([(304,172),(318,166),(324,138),(334,122)],4),([(304,172),(316,200),(322,214)],4),([(250,172),(262,206)],4)]
def setup():
    a=np.array(RIVER,'f4');so.setriver(a.ctypes.data_as(ctypes.c_void_p),len(a));p=np.array(PEAKS,'f4');so.setpeaks(p.ctypes.data_as(ctypes.c_void_p),len(p));so.setroads(len(ROADS))
    for i,(r,w) in enumerate(ROADS): q=np.array(r,'f4');so.setroad(i,q.ctypes.data_as(ctypes.c_void_p),len(r),ctypes.c_float(w))
setup()
def rd(sx,sy):
    b=1e9
    for r,w in ROADS:
        for (ax,ay),(bx,by) in zip(r,r[1:]):
            dx,dy=bx-ax,by-ay;t=max(0,min(1,((sx-ax)*dx+(sy-ay)*dy)/(dx*dx+dy*dy+1e-6)));b=min(b,math.hypot(sx-ax-t*dx,2*(sy-ay-t*dy))-w)
    return b
def trees():
    rnd=random.Random(1347);T=[]
    def free(x,y,pad): return all(math.hypot(x-px,2*(y-py))>pad+(9 if k in('castillo','catedral') else 0)-(16 if k in('pozo',) else 0) for k,(l,px,py,_) in PAR.items() if k not in('muralla','torres'))
    for i in range(2600):
        x=rnd.uniform(-8,350);y=rnd.uniform(74,262)
        r=rv(x,y)
        if r<16: continue
        edge=min(x/60,1);back=max(0,1-(y-78)/26);left=max(0,1-x/40);right=1 if x>rv(x,y)+240 and x>296 else 0;front=max(0,(y-244)/12)
        # lvl: tree disappears when camino >= lvl
        if any(math.hypot(x-a,2*(y-b))<5.6 for a,b,_,_,_,_ in T): continue
        if back>.35 and free(x,y,29): lvl=9 if y<86 else rnd.choice((2,3,9))
        elif right and free(x,y,26): lvl=rnd.choice((2,3,9,9))
        elif y>243 and not 108<x<160: lvl=rnd.choice((3,9,9)) if y>254 else 0
        elif free(x,y,28) and rd(x,y)>2: lvl=rnd.choice((2,3,9))
        elif rd(x,y)>-1 : lvl=1 if not free(x,y,14) else rnd.choice((1,2))
        else: continue
        g=min(math.hypot(x-100,2*(y-205))/88,math.hypot(x-250,2*(y-190))/64,math.hypot(x-62,2*(y-150))/56,math.hypot(x-168,2*(y-150))/50)
        if lvl<9 and g<1 and rnd.random()<.93: lvl=0
        elif lvl in(1,2) and rnd.random()<.45: lvl=0
        if rnd.random()<(.0 if lvl==0 else 1): T.append((x,y,lvl,rnd.random(),rnd.random(),rnd.random()))
    return sorted(T,key=lambda t:t[1])
TR=trees()
DEC=[[(96,150,66),(124,170,76),(228,160,180),(108,158,70)],[(82,132,56),(94,146,60),(74,122,54),(104,150,62)],[(214,124,48),(196,88,44),(224,164,62),(150,140,60)],[(120,100,84)]*4]
def scene(camino,puente,acue,season,night):
    m=M()
    for x,y,l,a,b,c in TR:
        if camino>=l and l!=9: continue
        X,Y=wpos(x,y);z=0
        con=a<(.75 if y<92 or x>300 else .42)
        if con: m.conifer(X,Y,14+8*b,4.2+1.6*b,[(66,112,72),(52,100,62),(58,98,60),(54,92,70)][season])
        elif season==3:
            m.cyl(X,Y,0,7,.9,FLAT,(112,86,70),5)
            for k in range(5): q=k*1.26+c*6;m.id+=1;m.tri((X,Y,5),(X+.9,Y-.9,5.4),(X+4*math.cos(q),Y+4*math.sin(q),11+2*b),FLAT,(112,86,70))
            m.sph(X,Y,10,2.6,FLAT,(214,222,234),.7)
        else: m.tree(X,Y,3.6+1.9*b,DEC[season][int(c*4)],3)
    rnd=random.Random(5)
    for i in range(46):
        x=rnd.uniform(0,342);y=rnd.uniform(92,258);r=rv(x,y)
        if 12.5<r<17: X,Y=wpos(x,y);m.sph(X,Y,0,rnd.uniform(1.2,2.4),ROCK,(150,146,142),.8)
    # bridge along world x at screen (262,158)->(306,180)
    if puente:
        A=wpos(258,157);x0,y0=A;L=50
        if puente==1:
            m.box(x0,y0-4,1.4,x0+L,y0+4,2.6,PLANK,PLK)
            for i in range(9):
                for d in(-4,3.2): m.box(x0+i*L/8.2,y0+d,-3,x0+i*L/8.2+.9,y0+d+.8,6,FLAT,TIM)
            for d in(-4,3.4): m.box(x0,y0+d,4.8,x0+L,y0+d+.6,5.6,FLAT,TIM)
        else:
            n=12
            for i in range(n):
                t0,t1=i/n,(i+1)/n;zz=lambda t:2+6*math.sin(math.pi*t);a,b=x0+L*t0,x0+L*t1;za,zb=zz(t0),zz(t1);m.id+=0 if i else 1
                m.quad((a,y0-5,za),(b,y0-5,zb),(b,y0+5,zb),(a,y0+5,za),COBBLE,(206,196,172))
                lo=lambda t:-3 if (t*3)%1<.2 or (t*3)%1>.8 else -3+7.5*math.sin(math.pi*(((t*3)%1)-.2)/.6)
                tm=(t0+t1)/2;m.quad((a,y0+5,min(lo(tm),za)),(b,y0+5,min(lo(tm),zb)),(b,y0+5,zb+2.4),(a,y0+5,za+2.4),STONE,STL)
                m.quad((a,y0-5,za),(b,y0-5,zb),(b,y0-5,zb+2.4),(a,y0-5,za+2.4),STONE,STL);m.quad((a,y0+4,za+2.4),(b,y0+4,zb+2.4),(b,y0+5,zb+2.4),(a,y0+5,za+2.4),FLAT,STL)
            for i in(.06,.94): m.lamp(x0+L*i,y0+6.5)
    if acue: # from the back mountains towards the town, along world y? runs along x behind the first row
        x0,y0=wpos(-6,74);L=96
        for i in range(8):
            X=x0+i*12.4;m.box(X,y0-1.6,0,X+3.4,y0+1.6,17,*ST)
        m.box(x0,y0-1.8,16,x0+L,y0+1.8,20,*ST);m.box(x0,y0-.8,20,x0+L,y0+.8,20.2,FLAT,(104,170,206))
        for i in range(7):
            X=x0+i*12.4+3.4
            for k in range(4): h=[3.4,1.6,1.6,3.4][k];m.box(X+k*2.25,y0-1.6,16-h,X+k*2.25+2.25,y0+1.6,16,FLAT,STL)
    a=run(m,4|(1 if night else 0)|(2 if season==3 else 0),season,camino)
    im=np.zeros((H,W,4),'u1')
    top,bot=((18,28,62),(58,78,122)) if night else [((104,172,222),(214,232,236)),((86,160,220),(222,232,224)),((120,160,198),(244,222,190)),((140,172,204),(226,234,242))][season]
    for y in range(H): t=min(1,y/64);t=int(t*13)/13;im[y,:,:3]=[top[k]+(bot[k]-top[k])*t for k in range(3)]
    im[...,3]=255
    r=random.Random(9)
    if night:
        for i in range(70): x,y=r.randrange(W),int(r.random()**1.4*46);im[y,x,:3]=(226,232,255) if r.random()<.4 else (140,156,200)
    pil=Image.fromarray(im);pil.alpha_composite(Image.fromarray(a));o=np.array(pil).astype('f4')
    # aerial haze on far mountains
    d=np.array(a[...,3])>0;hz=np.array((66,86,130) if night else (196,214,226),'f4')
    for y in range(0,86):
        k=.42*(1-y/86)
        o[y,:,:3]=np.where(d[y,:,None],o[y,:,:3]*(1-k)+hz*k,o[y,:,:3])
    return o.astype('u1')
def compose(bg,items,mode):
    im=Image.fromarray(bg.copy())
    for k,p in sorted(items,key=lambda t:(PAR[t[0]][0],t[0] in('muralla','torres'),PAR[t[0]][2],PAR[t[0]][1])): im.alpha_composite(Image.fromarray(run(make(k,p),mode)))
    return im
if __name__=='__main__':
    import time;t=time.time()
    one=[('cabana',1),('lenador',1),('huerto',1)]
    full=[(k,v[3]) for k,v in PAR.items()]
    mid=[(k,1) for k in('cabana','lenador','huerto','pozo','cantera','almacen','casasA','granja','molino','panaderia','establo','carpinteria','herreria','casasM','mercado','posada','iglesia','ayuntamiento','muralla','casasP')]
    out=Image.new('RGB',(W*2*2,H*2*2))
    for i,(it,c,pu,ac,se,ni) in enumerate(((one,0,0,0,1,0),(mid,1,1,0,2,0),(full,3,2,1,1,0),(full,3,2,1,1,1))):
        im=compose(scene(c,pu,ac,se,ni),it,(1 if ni else 0)|(2 if se==3 else 0));out.paste(im.convert('RGB').resize((W*2,H*2),0),((i%2)*W*2,(i//2)*H*2))
    out.save('bg.png');print(time.time()-t,len(TR))
