import numpy as np, ctypes, math
so=ctypes.CDLL('/home/claude/art/rend.so')
DT=np.dtype([('a','f4',3),('e1','f4',3),('e2','f4',3),('n','f4',3),('type','i4'),('mat','i4'),('id','i4'),('col','f4',3),('p','f4',4)])
assert DT.itemsize==so.primsize()
FLAT,TILE,THATCH,STONE,PLANK,LOG,PLASTER,COBBLE,DIRT,CROP,LEAF,WATER,WIN,GRASS,ROCK,SLATE,CLOTH,GOLD,BRICK,FIRE,SHEEP=range(21)
TER=(196,100,64);TER2=(172,82,56);SLT=(98,112,136);THA=(214,176,96);STO=(172,166,156);STL=(214,204,182);PLA=(238,220,184);TIM=(104,68,42);PLK=(156,110,68);DRT=(170,138,94);COB=(168,160,146);GLD=(236,190,84);RED=(178,48,42);BLU=(52,88,150);GLS=(70,96,128);GRN=(86,132,62)
W,H=342,262
def wpos(sx,sy): return (sy+sx/2, sy-sx/2)
class M:
    def __init__(s): s.P=[];s.L=[];s.id=1
    def tri(s,a,b,c,m,col):
        a,b,c=[np.array(q,float) for q in(a,b,c)]
        s.P.append((a,b-a,c-a,(0,0,0),0,m,s.id,np.array(col)/255.,(0,0,0,0)))
    def quad(s,a,b,c,d,m,col): s.tri(a,b,c,m,col);s.tri(a,c,d,m,col)
    def sph(s,x,y,z,r,m,col,zs=1.): s.P.append(((x,y,z),(0,0,0),(0,0,0),(0,0,0),1,m,s.id,np.array(col)/255.,(r,zs,0,0)));s.id+=1
    def light(s,x,y,z,r=22,k=1.): s.L.append((x,y,z,r,1.0*k,.62*k,.28*k))
    def box(s,x0,y0,z0,x1,y1,z1,m,col,tm=None,tc=None):
        s.id+=1
        s.quad((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),m,col); s.quad((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),m,col)
        s.quad((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1),m,col); s.quad((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),m,col)
        s.quad((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),tm if tm is not None else m,tc or col)
    def flat(s,x0,y0,x1,y1,m,col,z=.15): s.id+=1;s.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),m,col)
    def gable(s,x0,y0,x1,y1,z,h,ax,m,col,wm,wc,o=1.6,oe=1.2):
        s.id+=1
        if ax=='x': # ridge along x
            ym=(y0+y1)/2;k=h/((y1-y0)/2);zo=z-o*k;X0,X1=x0-oe,x1+oe
            s.tri((x1,y0,z),(x1,y1,z),(x1,ym,z+h),wm,wc);s.tri((x0,y0,z),(x0,y1,z),(x0,ym,z+h),wm,wc);s.id+=1
            s.quad((X0,y1+o,zo),(X1,y1+o,zo),(X1,ym,z+h),(X0,ym,z+h),m,col);s.id+=1;s.quad((X0,y0-o,zo),(X1,y0-o,zo),(X1,ym,z+h),(X0,ym,z+h),m,col)
            t=1.1;s.id+=1
            s.quad((X1,y1+o,zo-t),(X1,y1+o,zo),(X1,ym,z+h),(X1,ym,z+h-t),PLANK,TIM);s.quad((X1,y0-o,zo-t),(X1,y0-o,zo),(X1,ym,z+h),(X1,ym,z+h-t),PLANK,TIM)
        else:
            xm=(x0+x1)/2;k=h/((x1-x0)/2);zo=z-o*k;Y0,Y1=y0-oe,y1+oe
            s.tri((x0,y1,z),(x1,y1,z),(xm,y1,z+h),wm,wc);s.tri((x0,y0,z),(x1,y0,z),(xm,y0,z+h),wm,wc);s.id+=1
            s.quad((x1+o,Y0,zo),(x1+o,Y1,zo),(xm,Y1,z+h),(xm,Y0,z+h),m,col);s.id+=1;s.quad((x0-o,Y0,zo),(x0-o,Y1,zo),(xm,Y1,z+h),(xm,Y0,z+h),m,col)
            t=1.1;s.id+=1
            s.quad((x1+o,Y1,zo-t),(x1+o,Y1,zo),(xm,Y1,z+h),(xm,Y1,z+h-t),PLANK,TIM);s.quad((x0-o,Y1,zo-t),(x0-o,Y1,zo),(xm,Y1,z+h),(xm,Y1,z+h-t),PLANK,TIM)
    def hip(s,x0,y0,x1,y1,z,h,m,col,o=1.6,f=.5):
        s.id+=1;x0-=o;y0-=o;x1+=o;y1+=o;d=min(x1-x0,y1-y0)*f
        if x1-x0>=y1-y0: a=(x0+d,(y0+y1)/2,z+h);b=(x1-d,(y0+y1)/2,z+h)
        else: a=((x0+x1)/2,y0+d,z+h);b=((x0+x1)/2,y1-d,z+h)
        A,B,C,D=(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)
        if x1-x0>=y1-y0: s.quad(D,C,b,a,m,col);s.id+=1;s.tri(B,C,b,m,col);s.id+=1;s.quad(A,B,b,a,m,col);s.tri(A,D,a,m,col)
        else: s.quad(B,C,b,a,m,col);s.id+=1;s.tri(D,C,b,m,col);s.id+=1;s.quad(A,D,b,a,m,col);s.tri(A,B,a,m,col)
    def cyl(s,x,y,z0,z1,r,m,col,n=14,r1=None,cap=True,cm=None,cc=None):
        s.id+=1;r1=r if r1 is None else r1
        for i in range(n):
            a,b=2*math.pi*i/n,2*math.pi*(i+1)/n
            p,q=(x+r*math.cos(a),y+r*math.sin(a),z0),(x+r*math.cos(b),y+r*math.sin(b),z0);P,Q=(x+r1*math.cos(a),y+r1*math.sin(a),z1),(x+r1*math.cos(b),y+r1*math.sin(b),z1)
            s.quad(p,q,Q,P,m,col) if r1>0.01 else s.tri(p,q,(x,y,z1),m,col)
            if cap and r1>0.01: s.tri(P,Q,(x,y,z1),cm if cm is not None else m,cc or col)
    def cone(s,x,y,z,h,r,m,col,n=14): s.cyl(x,y,z,z+h,r,m,col,n,0)
    # decals: f 'L' = +y face (left), 'R' = +x face (right). c = coordinate on the face axis, k = the plane
    def dec(s,f,k,c,z,w,h,m,col,e=.3):
        s.id+=1
        if f=='L': s.quad((c-w/2,k+e,z),(c+w/2,k+e,z),(c+w/2,k+e,z+h),(c-w/2,k+e,z+h),m,col)
        else: s.quad((k+e,c-w/2,z),(k+e,c+w/2,z),(k+e,c+w/2,z+h),(k+e,c-w/2,z+h),m,col)
    def win(s,f,k,c,z,w=2.6,h=3.4,fr=TIM,lit=True,arch=False):
        if fr: s.dec(f,k,c,z-.8,w+1.6,h+1.8,FLAT,fr,.2)
        s.dec(f,k,c,z,w,h,WIN if lit else FLAT,GLS if lit else(50,46,56),.4)
        if lit and w>=2.2:
            p=(c,k+3,z+1) if f=='L' else (k+3,c,z+1);s.light(*p,13,.55)
    def door(s,f,k,c,w=4,h=6.5,col=(92,54,32)): s.dec(f,k,c,0,w+1.4,h+.9,FLAT,(74,50,36),.2);s.dec(f,k,c,0,w,h,PLANK,col,.45)
    def beams(s,x0,y0,x1,y1,z0,z1,n=3,col=TIM):
        for f,k,a,b in(('L',y1,x0,x1),('R',x1,y0,y1)):
            for i in range(n+1): s.dec(f,k,a+.5+(b-a-1)*i/n,z0,1.1,z1-z0,FLAT,col,.15)
            s.dec(f,k,(a+b)/2,z1-1,b-a,1.1,FLAT,col,.15);s.dec(f,k,(a+b)/2,z0,b-a,1,FLAT,col,.15)
    def cren(s,x0,y0,x1,y1,z,col=STO,st=4,w=2,h=2.6,t=1.6,sides='LRlr'):
        n=int((x1-x0)//st)
        for i in range(n+1):
            x=x0+(x1-x0-w)*i/max(n,1)
            if 'L' in sides: s.box(x,y1-t,z,x+w,y1,z+h,FLAT,col)
            if 'l' in sides: s.box(x,y0,z,x+w,y0+t,z+h,FLAT,col)
        n=int((y1-y0)//st)
        for i in range(n+1):
            y=y0+(y1-y0-w)*i/max(n,1)
            if 'R' in sides: s.box(x1-t,y,z,x1,y+w,z+h,FLAT,col)
            if 'r' in sides: s.box(x0,y,z,x0+t,y+w,z+h,FLAT,col)
    def chim(s,x,y,z0,z1,col=(150,120,104)): s.box(x-1.5,y-1.5,z0,x+1.5,y+1.5,z1,BRICK,col);s.box(x-2,y-2,z1,x+2,y+2,z1+1,FLAT,(110,92,84))
    def flag(s,x,y,z,h=10,col=RED,l=6): s.box(x-.45,y-.45,z,x+.45,y+.45,z+h,FLAT,(120,90,60));s.id+=1;s.quad((x,y,z+h-4),(x+l*.7,y-l*.7,z+h-3.4),(x+l*.7,y-l*.7,z+h),(x,y,z+h),FLAT,col)
    def lamp(s,x,y): s.box(x-.4,y-.4,0,x+.4,y+.4,7,FLAT,(70,56,46));s.box(x-1,y-1,7,x+1,y+1,9.4,FIRE,(255,190,90));s.light(x,y,7,26,.9)
    def crate(s,x,y,r=2.2,z=0): s.box(x-r,y-r,z,x+r,y+r,z+r*1.7,PLANK,(178,130,80))
    def barrel(s,x,y,z=0): s.cyl(x,y,z,z+4,1.9,PLANK,(142,94,56),8)
    def logs(s,x,y,n=3,l=10):
        for i in range(n):
            for j in range(n-i): s.box(x,y+j*2.6+i*1.3,i*2.2,x+l,y+j*2.6+i*1.3+2.2,i*2.2+2.1,LOG,(150,102,62));s.dec('R',x+l,y+j*2.6+i*1.3+1.1,i*2.2+.3,1.6,1.5,FLAT,(214,172,116))
    def fence(s,x0,y0,x1,y1,col=(146,106,68)):
        n=max(1,int(max(abs(x1-x0),abs(y1-y0))/4))
        for i in range(n+1): x=x0+(x1-x0)*i/n;y=y0+(y1-y0)*i/n;s.box(x-.5,y-.5,0,x+.5,y+.5,3.6,FLAT,col)
        for z in(1.3,2.7): s.id+=1;s.quad((x0,y0,z),(x1,y1,z),(x1,y1,z+.8),(x0,y0,z+.8),FLAT,col)
    def conifer(s,x,y,h=20,r=6,col=(52,98,62)):
        s.cyl(x,y,0,h*.2,1,FLAT,(92,64,44),6)
        for i,(z,k) in enumerate(((.12,1),(.36,.78),(.6,.52))): s.cone(x,y,h*z,h*(.44),r*k,LEAF,col,9)
    def tree(s,x,y,r=6,col=(92,142,60),h=5):
        s.cyl(x,y,0,h,1.1,FLAT,(104,74,50),6);s.sph(x,y,h+r*.75,r,LEAF,col,.95);s.sph(x-r*.55,y+r*.5,h+r*.45,r*.62,LEAF,col,.9);s.sph(x+r*.6,y-r*.1,h+r*.4,r*.6,LEAF,col,.9)
    def bush(s,x,y,r=2.4,col=(84,128,58)): s.sph(x,y,r*.5,r,LEAF,col,.85)
    def house(s,x0,y0,x1,y1,h,rh,ax='x',wall=(PLASTER,PLA),roof=(TILE,TER),nL=2,nR=1,door='L',chim=True,beam=True,fl=1,base=True):
        s.box(x0,y0,0,x1,y1,h,*wall)
        if base: s.box(x0-.4,y0-.4,0,x1+.4,y1+.4,1.6,STONE,STO)
        if beam:
            fh=h/fl
            for f in range(fl): s.beams(x0,y0,x1,y1,1.5+f*fh if f==0 else f*fh,(f+1)*fh,max(2,int((x1-x0)//7)))
        s.gable(x0,y0,x1,y1,h,rh,ax,roof[0],roof[1],wall[0],wall[1])
        fh=h/fl
        for f in range(fl):
            z=f*fh+fh*.38
            for i in range(nL):
                c=x0+(x1-x0)*(i+.5)/nL
                if f==0 and door=='L' and i==nL//2: s.door('L',y1,c,3.8,min(6.6,fh*.75))
                else: s.win('L',y1,c,z,2.6,min(3.6,fh*.42))
            for i in range(nR):
                c=y0+(y1-y0)*(i+.5)/nR
                if f==0 and door=='R' and i==nR//2: s.door('R',x1,c,3.8,min(6.6,fh*.75))
                else: s.win('R',x1,c,z,2.6,min(3.6,fh*.42))
        if ax=='x' and rh>7: s.win('R',x1,(y0+y1)/2,h+rh*.25,2.2,2.6)
        if ax=='y' and rh>7: s.win('L',y1,(x0+x1)/2,h+rh*.25,2.2,2.6)
        if chim:
            if ax=='x': s.chim(x0+(x1-x0)*.28,(y0+y1)/2-2.5,h+rh*.4,h+rh+4)
            else: s.chim((x0+x1)/2-2.5,y0+(y1-y0)*.3,h+rh*.4,h+rh+4)
    def tower(s,x,y,r,h,wall=(STONE,STO),roof=(TILE,TER),rh=12,win=2,cren=False):
        s.cyl(x,y,0,h,r,wall[0],wall[1],16);s.cyl(x,y,h-1.4,h+1,r+1.1,wall[0],wall[1],16)
        if roof: s.cone(x,y,h+1,rh,r+2,roof[0],roof[1],16)
        if cren:
            for i in range(8): a=i*math.pi/4+.2;s.box(x+r*math.cos(a)-1,y+r*math.sin(a)-1,h+1,x+r*math.cos(a)+1,y+r*math.sin(a)+1,h+3.4,FLAT,wall[1])
        for i in range(win):
            z=h*(.35+.35*i);s.win('L',y+r,x,z,1.8,3.2,None);s.win('R',x+r,y,z,1.8,3.2,None)
            s.light(x,y+r+3,z,12,.5)
def run(m,mode=0,season=1,camino=0,w=W,h=H,x0=0,y0=0,lights=None):
    P=np.zeros(len(m.P),DT)
    for i,p in enumerate(m.P): P[i]=p
    L=np.array(m.L if lights is None else lights,'f4').reshape(-1,7) if (m.L or lights) else np.zeros((0,7),'f4')
    out=np.zeros((h,w,4),'u1')
    so.render(P.ctypes.data_as(ctypes.c_void_p),len(P),w,h,x0,y0,mode,season,camino,L.ctypes.data_as(ctypes.c_void_p),len(L),out.ctypes.data_as(ctypes.c_void_p))
    return out
