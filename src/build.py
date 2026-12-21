from lib import *
# id: (layer, sx, sy, phases)
PAR={'lenador':(0,30,106,2),'molino':(0,80,102,2),'castillo':(0,140,104,3),'palacio':(0,206,104,2),'mina':(0,320,112,2),
'granja':(1,48,126,2),'academia':(1,100,128,2),'hospital':(1,180,127,2),'catedral':(1,238,126,2),'maravilla':(5,318,224,3),
'huerto':(2,22,147,2),'biblioteca':(2,74,147,2),'casasP':(2,126,147,2),'embajada':(2,176,147,1),'cuartel':(2,226,148,2),
'establo':(3,48,167,2),'iglesia':(3,100,167,2),'ayuntamiento':(3,152,167,2),'gremios':(3,204,167,2),'cantera':(3,322,150,2),
'almacen':(4,22,187,2),'carpinteria':(4,74,187,2),'plaza':(4,126,187,2),'pozo':(4,157,188,1),'mercado':(4,190,187,2),'monumento':(4,226,189,1),'puerto':(4,264,192,2),
'herreria':(5,48,207,2),'cabana':(5,100,207,4),'casasM':(5,152,207,2),'posada':(5,204,207,2),'jardines':(5,250,211,1),
'taller':(6,22,227,2),'casasA':(6,74,227,2),'telar':(6,126,227,2),'panaderia':(6,178,227,2),'fundicion':(6,230,227,2),'muralla':(6,130,250,3),'torres':(6,130,250,1)}
WD=(PLANK,PLK);LG=(LOG,(158,112,70));PL=(PLASTER,PLA);ST=(STONE,STL);SG=(STONE,STO);TH=(THATCH,THA);TT=(TILE,TER);T2=(TILE,TER2);SL=(SLATE,SLT);BR=(BRICK,(176,104,78))
def yard(m,x,y,a=11,b=11,mat=DIRT,col=DRT): m.flat(x-a,y-b,x+a,y+b,mat,col)
def lenador(m,x,y,p):
    if p==1:
        yard(m,x+3,y+3,8,8);m.house(x-10,y-9,x+3,y+2,7,7,'x',LG,TH,1,1,'L',False,False,1,False);m.logs(x-6,y+6,3,11);m.cyl(x+9,y-3,0,2.4,1.8,LOG,(150,104,64),8,None,True,FLAT,(214,172,116));m.conifer(x+9,y-10,17,5)
    else:
        yard(m,x,y,12,12);m.house(x-11,y-11,x+7,y+1,9,8,'x',WD,TT,2,1,'L',True,False);m.logs(x-11,y+5,4,11);m.logs(x+3,y+7,2,8)
        m.box(x+8,y-9,0,x+12,y+1,1,PLANK,PLK);m.cyl(x+10,y-4,1,6,3,FLAT,(170,176,182),10);m.crate(x+10,y+3.5);m.lamp(x+1,y+5)
def molino(m,x,y,p):
    c=PL if p==1 else ST;yard(m,x+2,y+2,8,8)
    h=20 if p==1 else 27;m.cyl(x,y,0,h,8,c[0],c[1],14,5.6);m.cyl(x,y,0,2,8.6,STONE,STO,14)
    m.cone(x,y,h,8 if p==1 else 10,7.4,*(TH if p==1 else TT));m.door('L',y+7.7,x);m.win('L',y+6.6,x,h*.55,2.4,3);m.win('R',x+6.6,y,h*.55,2.4,3)
    # blades on the +y side, facing left
    cx,cz,ky=x,h+1,y+9.5;m.box(cx-.8,y+4,cz-.8,cx+.8,ky,cz+.8,FLAT,TIM)
    for a in (.5,2.07,3.64,5.21):
        dx,dz=math.cos(a),math.sin(a);l=14 if p==1 else 17;px,pz=-dz,dx;m.id+=1
        q=lambda r,w:(cx+dx*r+px*w,ky+.2,cz+dz*r+pz*w)
        m.quad(q(1,-.5),q(l,-.5),q(l,.6),q(1,.6),FLAT,(96,64,42));m.quad(q(3,.6),q(l,.6),q(l,4.2),q(3,3.4),FLAT,(238,226,200))
    m.barrel(x+9,y+3);m.crate(x+8,y-4,1.8)
    if p==2: m.house(x-13,y-8,x-6,y+6,7,5,'y',PL,TT,1,1,None,False,False);m.lamp(x+4,y+11)
def castillo(m,x,y,p):
    c=SG if p==1 else ST;rf=[SL,TT,SL][p-1];a=15;m.flat(x-17,y-17,x+17,y+17,COBBLE,COB)
    if p==1:
        m.box(x-9,y-9,0,x+7,y+7,24,*c);m.cren(x-9,y-9,x+7,y+7,24,c[1])
        for f,k,q in(('L',y+7,x-1),('R',x+7,y-1)):
            m.win(f,k,q-4,12,2,4,None);m.win(f,k,q+4,12,2,4,None);m.win(f,k,q,18,2,3,None)
        m.door('L',y+7,x-1,5,8);m.tower(x-9,y+7,4,30,c,rf,9);m.tower(x+7,y-9,4,30,c,rf,9);m.flag(x-1,y-1,24,16);return
    hw=11 if p==2 else 13
    for (X0,Y0,X1,Y1) in((x-a,y+a-3,x+a,y+a),(x+a-3,y-a,x+a,y+a),(x-a,y-a,x+a,y-a+3),(x-a,y-a,x-a+3,y+a)): m.box(X0,Y0,0,X1,Y1,hw,*c);m.cren(X0,Y0,X1,Y1,hw,c[1],sides='LR')
    h=30 if p==2 else 38;m.box(x-8,y-9,0,x+7,y+6,h,*c);m.box(x-8.8,y-9.8,h-2,x+7.8,y+6.8,h,*c);m.cren(x-8.8,y-9.8,x+7.8,y+6.8,h,c[1])
    for f,k,q in(('L',y+6,x),('R',x+7,y-1)):
        for z in range(15,h-6,7):
            for d in(-4,0,4): m.win(f,k,q+d,z,1.8,3.6,None)
    th=hw+8
    for X,Y in((x-a+1,y-a+1),(x+a-1,y-a+1),(x-a+1,y+a-1),(x+a-1,y+a-1)): m.tower(X,Y,4.2,th if p==2 else th+3,c,rf,10,1)
    m.tower(x-8,y-9,4.5,h+9,c,rf,13);m.tower(x+7,y+6 if p==3 else y-9,3.6,h+6,c,rf,12)
    if p==3: m.tower(x-8,y+6,3.6,h+4,c,rf,11);m.gable(x-7,y-7,x+6,y+4,h,9,'x',*rf,*c)
    m.box(x-4,y+a-1,0,x+4,y+a+2,hw+3,*c);m.cren(x-4,y+a-1,x+4,y+a+2,hw+3,c[1],3.2);m.door('L',y+a+2,x,5,8);m.flag(x-8,y-9,h+20,9,RED,7);m.flag(x+a-1,y+a-1,th+9,7,BLU,5);m.lamp(x-7,y+a+4);m.lamp(x+7,y+a+4)
def palacio(m,x,y,p):
    m.flat(x-14,y-12,x+14,y+14,COBBLE,(206,196,172));c=ST
    m.box(x-13,y-10,0,x+11,y+2,16,*c);m.hip(x-13,y-10,x+11,y+2,16,9,*SL)
    for i in range(5):
        for z in(3.5,10): m.win('L',y+2,x-10.6+i*4.9,z,2,4,GLD if z>5 else None)
    for i in range(2):
        for z in(3.5,10): m.win('R',x+11,y-7+i*6,z,2,4,None)
    if p==2:
        for X in(x-13,x+11): m.tower(X,y+1,4,21,c,SL,12,2)
        m.box(x-4,y+2,0,x+3,y+6,19,*c);m.gable(x-4,y+2,x+3,y+6,19,6,'y',*SL,*c);m.door('L',y+6,x-.5,4,8);m.sph(x-.5,y-4,29,3.4,GOLD,GLD);m.flag(x-.5,y-4,31,9,BLU)
    else: m.door('L',y+2,x-.8,4,8)
    m.bush(x-9,y+10,2.4);m.bush(x+8,y+10,2.4);m.lamp(x-3,y+12);m.box(x-1,y+8,0,x+2,y+11,1.6,FLAT,(206,196,172))
def mina(m,x,y,p):
    m.id+=1
    for (a,b,r,z) in((-5,-7,10,1),(4,-9,8,1.1),(-9,1,6,.9)): m.sph(x+a,y+b,0,r,ROCK,(148,140,140),z)
    m.box(x-5,y-3,0,x+4,y+4,10,ROCK,(138,130,130));m.dec('L',y+4,x-.5,0,6,7.5,FLAT,(36,30,34),.3);m.dec('L',y+4,x-4,0,1.4,8.4,FLAT,TIM,.6);m.dec('L',y+4,x+3,0,1.4,8.4,FLAT,TIM,.6);m.dec('L',y+4,x-.5,7.6,9,1.6,FLAT,TIM,.6)
    m.box(x-2,y+4,0,x-1.4,y+13,.5,FLAT,(110,104,104));m.box(x+.4,y+4,0,x+1,y+13,.5,FLAT,(110,104,104));m.box(x-2.4,y+7,1,x+1.4,y+11,4,PLANK,(120,84,56));m.sph(x-.5,y+9,4,1.8,ROCK,(70,66,74));m.lamp(x-5,y+7)
    if p==2: m.house(x+6,y-3,x+13,y+6,8,6,'y',WD,T2,1,1,'L',True,False);m.box(x-7,y-6,8,x-3,y-2,20,PLANK,(132,92,58));m.hip(x-7,y-6,x-3,y-2,20,4,*T2,1);m.sph(x+8,y+10,0,2.6,ROCK,(76,72,80));m.sph(x+11,y+9,0,2,ROCK,(180,120,90))
def crops(m,x0,y0,x1,y1,c,h=2.2):
    m.box(x0,y0,0,x1,y1,h,CROP,c)
def granja(m,x,y,p):
    m.house(x-12,y-12,x-2,y-3,8,8,'x',WD,TT if p==2 else TH,1,1,'L',False,False)
    crops(m,x+1,y-12,x+12,y+0,(236,190,82),3);crops(m,x-12,y+2,x+0,y+12,(222,178,76),2.6);crops(m,x+2,y+2,x+12,y+12,(150,172,74) if p==1 else (236,190,82),2)
    if p==2: m.cyl(x-1,y-8,0,14,2.8,PLANK,(170,120,76),10);m.cone(x-1,y-8,14,4,3.4,*TT);m.box(x-10,y-1,0,x-6,y+1.6,3,THATCH,(226,184,90))
    m.fence(x-13,y+13,x+13,y+13);m.fence(x+13,y-13,x+13,y+13)
def academia(m,x,y,p):
    m.flat(x-12,y-12,x+12,y+12,COBBLE,(206,196,172));c=ST;m.box(x-10,y-10,0,x+9,y+6,2,FLAT,(214,206,186));m.box(x-9,y-9,2,x+7,y+2,14,*c);m.gable(x-9,y-10,x+8,y+6,14,8,'x',*(TT if p==1 else SL),*c)
    for i in range(6): X=x-8.4+i*3.2;m.cyl(X,y+4.6,2,14,1.05,FLAT,(240,232,214),8)
    m.door('L',y+2,x-.6,4,8);m.win('R',x+7,y-4,6,2.2,4,None);m.win('R',x+7,y-1,6,2.2,4,None);m.dec('R',x+8.2,y-2,16,3,3,GOLD,GLD,1.4)
    if p==2: m.cyl(x-1,y-4,18,25,4.4,*c);m.sph(x-1,y-4,25,4.6,SLATE,(86,130,128),.9);m.flag(x-1,y-4,29,7,BLU,5)
    m.bush(x+10,y+9);m.bush(x-10,y+10);m.lamp(x+4,y+10)
def hospital(m,x,y,p):
    yard(m,x,y,12,12,COBBLE,COB);m.house(x-11,y-9,x+9,y+1,12 if p==1 else 16,9,'x',PL,T2,4,1,'L',True,True,2);k=y+1
    m.box(x+2,y+1,0,x+9,y+10,9,*PL);m.gable(x+2,y+1,x+9,y+10,9,6,'y',*T2,*PL);m.win('L',y+10,x+5.5,3.4);m.win('R',x+9,y+6,3.4)
    m.dec('L',y+10,x+5.5,9.6,1.2,4,FLAT,RED,.6);m.dec('L',y+10,x+5.5,11,3.4,1.2,FLAT,RED,.65);m.bush(x-8,y+7,2,(110,140,70));m.bush(x-4,y+8,2,(150,120,160))
    if p==2: m.tower(x-11,y+1,3.2,20,PL,T2,8,1);m.lamp(x-1,y+9)
def catedral(m,x,y,p):
    m.flat(x-15,y-13,x+15,y+15,COBBLE,(200,190,170));c=ST;h=18
    m.box(x-15,y-8,0,x+12,y+8,h*.6,*c);m.gable(x-15,y-8.5,x+12,y+8.5,h*.6,3,'x',*SL,*c)
    m.box(x-14,y-5,0,x+12,y+5,h,*c);m.gable(x-14,y-5,x+12,y+5,h,10,'x',*SL,*c,1.2,.6)
    for i in range(5): m.win('L',y+8,x-12.5+i*4.6,3.5,1.8,5,None);m.box(x-10.6+i*4.6,y+8,0,x-9.4+i*4.6,y+9.6,9,FLAT,STL)
    for Y in((y-7,y+7)): 
        th=30 if p==1 else 37;m.box(x+8,Y-3.6,0,x+15,Y+3.6,th,*c);m.hip(x+8,Y-3.6,x+15,Y+3.6,th,14 if p==2 else 7,*SL,.6);m.win('R',x+15,Y,th-9,2,6,None);m.win('L',Y+3.6,x+11.5,th-9,2,6,None);m.win('R',x+15,Y,10,2,5,None)
    m.door('R',x+13,y,5,9);m.s=0;m.dec('R',x+12.4,y,13,5,5,WIN,(90,110,170),.5);m.light(x+18,y,12,20,.8)
    if p==2: m.cyl(x-3,y,h+6,h+12,3,*c);m.cone(x-3,y,h+12,16,3.8,*SL);m.sph(x+11.5,y+7,52,1,GOLD,GLD)
def maravilla(m,x,y,p):
    m.box(x-13,y-13,0,x+12,y+12,4,*ST);m.box(x-10,y-10,4,x+9,y+9,8,*ST);m.cren(x-13,y-13,x+12,y+12,4,STL,5,1.6,1.6)
    if p==1:
        m.cyl(x,y,8,17,6,*ST);
        for a,b in((-9,-9),(8,-9),(-9,8),(8,8)): m.box(x+a,y+b,4,x+a+1,y+b+1,26,FLAT,(150,108,70))
        for z in(14,21): m.box(x-9,y+8,z,x+9,y+9,z+1,PLANK,PLK);m.box(x+8,y-9,z,x+9,y+9,z+1,PLANK,PLK)
        m.crate(x+11,y+15);return
    m.cyl(x,y,8,34 if p==2 else 40,6.4,*ST,16,5.4);t=34 if p==2 else 40
    for z in(14,22,30): m.win('L',y+6,x,z,2,4,None);m.win('R',x+6,y,z,2,4,None)
    m.cyl(x,y,t-1,t+1,7,FLAT,STL,16)
    if p==2: m.cone(x,y,t+1,8,6,PLANK,PLK)
    else:
        for i in range(8): a=i*math.pi/4;m.cyl(x+5*math.cos(a),y+5*math.sin(a),t+1,t+8,.7,FLAT,(240,232,214),6)
        m.cyl(x,y,t+1,t+7,3,FIRE,(255,206,110));m.light(x+8,y+8,t+3,34,1.);m.cyl(x,y,t+8,t+9.4,6.6,FLAT,STL,16);m.sph(x,y,t+9,5.6,GOLD,GLD);m.box(x-.5,y-.5,t+14,x+.5,y+.5,t+20,GOLD,GLD)
    m.lamp(x-9,y+14);m.lamp(x+14,y-9)
def huerto(m,x,y,p):
    for i in range(3 if p==1 else 4):
        c=[(96,140,62),(140,164,70),(118,150,58),(170,120,70)][i];m.box(x-11,y-11+i*6,0,x+(5 if i<2 else 11),y-7+i*6,1,DIRT,(118,82,54));
        for k in range(5 if i<2 else 7): m.sph(x-9+k*3.1,y-9+i*6,1.4,1.5,LEAF,c)
    m.house(x+6,y-12,x+13,y-4,6,5,'y',WD,TH,1,1,'L',False,False,1,False)
    if p==2:
        for k in range(3): m.tree(x-9+k*9,y+11,3.4,(92,140,58),4);m.sph(x-8+k*9,y+13,7,.8,FLAT,(206,60,44))
    else: m.fence(x-12,y+12,x+12,y+12)
def biblioteca(m,x,y,p):
    yard(m,x,y,12,12,COBBLE,COB);m.house(x-10,y-9,x+8,y+4,18 if p==2 else 14,9,'x',ST,(TILE,(120,72,66)) if p==1 else SL,4,2,'L',False,False,2)
    if p==2: m.tower(x+8,y+4,3.8,25,ST,SL,11,2);m.dec('L',y+4,x-5,0,1,18,FLAT,STO,.2)
    m.dec('L',y+4,x+1,8,3,3,GOLD,GLD,.6);m.bush(x-9,y+8);m.lamp(x-1,y+9)
def casasP(m,x,y,p):
    if p==1: m.house(x-12,y-11,x-1,y+1,13,8,'y',SG,TT,2,2,'L',True,False,2);m.house(x+1,y-4,x+12,y+8,11,8,'x',ST,T2,2,1,'L',True,False,2);m.bush(x-6,y+6)
    else: m.house(x-12,y-12,x-1,y+0,19,8,'y',ST,TT,2,2,'L',True,False,3);m.house(x+1,y-9,x+12,y+3,17,9,'x',PL,T2,2,1,'L',True,True,2);m.house(x-9,y+3,x+3,y+12,11,7,'x',ST,TT,2,1,'L',True,False,2);m.lamp(x+7,y+8)
def embajada(m,x,y,p):
    m.flat(x-12,y-12,x+12,y+12,COBBLE,(206,196,172));m.box(x-9,y-9,0,x+8,y+5,15,*PL);m.hip(x-9,y-9,x+8,y+5,15,8,TILE,(70,118,116))
    for i in range(4):
        for z in(3,9.4): m.win('L',y+5,x-6.8+i*4.2,z,2,3.8,GLD)
    for i in range(3): m.win('R',x+8,y-6.5+i*4.4,9.4,2,3.8,GLD)
    m.door('R',x+8,y-2,4,7)
    for i,c in enumerate((RED,BLU,GLD,(70,130,80))): m.flag(x-9+i*6,y+10,0,16,c,5)
def cuartel(m,x,y,p):
    yard(m,x,y,13,12);m.house(x-12,y-11,x+8,y-2,10,7,'x',SG if p==1 else ST,T2,4,1,'L',True,False)
    if p==2: m.box(x+5,y-12,0,x+13,y-4,22,*ST);m.cren(x+5,y-12,x+13,y-4,22,STL);m.win('L',y-4,x+9,14,2,4,None);m.win('R',x+13,y-8,14,2,4,None);m.flag(x+9,y-8,22,12)
    else: m.flag(x+11,y-8,0,18)
    for i in range(3): X=x-9+i*7;m.box(X,y+6,0,X+1,y+7,6,FLAT,TIM);m.cyl(X+.5,y+7.2,3,6.6,1.9,FLAT,(206,60,44),8)
    m.fence(x-12,y+12,x+13,y+12);m.lamp(x+10,y+2)
def sheep(m,x,y): m.sph(x,y,2.1,1.7,SHEEP,(240,234,220),.85);m.sph(x+1.5,y+.8,2.6,.8,FLAT,(70,60,58))
def establo(m,x,y,p):
    m.house(x-12,y-12,x+5,y-2,9 if p==1 else 11,9,'x',(PLANK,(150,72,52)) if p==2 else WD,TH if p==1 else T2,1,1,'L',False,False);m.dec('L',y-2,x-7,0,4,5,FLAT,(60,40,34),.5)
    m.flat(x-12,y,x+12,y+12,GRASS,(132,160,76));m.fence(x-12,y+12.5,x+12.5,y+12.5);m.fence(x+12.5,y-1,x+12.5,y+12.5);m.box(x+7,y-10,0,x+12,y-4,5,THATCH,(228,186,92))
    for a,b in((-8,6),(-1,8),(6,4))+(((2,3),(9,9)) if p==2 else ()): sheep(m,x+a,y+b)
def iglesia(m,x,y,p):
    yard(m,x,y,12,12,COBBLE if p==2 else DIRT,COB if p==2 else DRT);c=PL if p==1 else ST;m.house(x-12,y-6,x+5,y+5,11,10,'x',c,TT,3,1,None,False,False);h=20 if p==1 else 27
    m.box(x+3,y-5,0,x+11,y+4,h,*c);m.hip(x+3,y-5,x+11,y+4,h,12 if p==1 else 17,*(TT if p==1 else SL),1.4,.6);m.door('R',x+11,y-.5,4,7);m.win('R',x+11,y-.5,h-7,2.4,4.6,None);m.win('L',y+4,x+7,h-7,2.4,4.6,None);m.dec('R',x+11,y-.5,9.5,3,3,WIN,(90,110,170),.5)
    m.box(x+6.6,y-.9,h+11,x+7.4,y-.1,h+(17 if p==1 else 22),GOLD,GLD);m.box(x+7,y-2,h+(14 if p==1 else 19),x+7.5,y+1,h+(15 if p==1 else 20),GOLD,GLD);m.tree(x-6,y+10,3.6)
def ayuntamiento(m,x,y,p):
    yard(m,x,y,12,12,COBBLE,COB)
    if p==1: m.house(x-11,y-9,x+9,y+4,15,10,'x',PL,TT,4,2,'L',True,True,2);m.tower(x+0,y-3,2.6,30,PL,TT,8,0);m.flag(x+0,y-3,37,8,GLD,5)
    else:
        m.house(x-11,y-9,x+9,y+4,19,11,'x',ST,SL,4,2,'L',True,False,2);m.box(x-3,y+1,0,x+4,y+7,35,*ST);m.hip(x-3,y+1,x+4,y+7,35,13,*SL,1.2,.6);m.dec('L',y+7,x+.5,26,4.4,4.4,FLAT,(244,236,214),.5);m.dec('L',y+7,x+.5,28,.8,2.2,FLAT,(40,34,34),.6);m.dec('R',x+4,y+4,26,4,4.4,FLAT,(244,236,214),.5);m.door('L',y+7,x+.5,4,8);m.flag(x+.5,y+4,46,8,RED,5)
    m.lamp(x-8,y+9);m.lamp(x+9,y+8)
def gremios(m,x,y,p):
    yard(m,x,y,12,12,COBBLE,COB)
    for i,(w,r,h) in enumerate(((PL,TT,15),((PLASTER,(206,150,110)),SL,18),((PLASTER,(176,192,170)),T2,14))[: 2 if p==1 else 3]): X=x-12+i*8;m.house(X,y-8,X+7.6,y+4,h,8,'y',w,r,2,2,'L',False,True,2);m.dec('L',y+4,X+6,7,1.8,3,FLAT,(GLD,RED,BLU)[i],1.6)
    m.crate(x-9,y+8);m.barrel(x-4,y+9);m.lamp(x+7,y+8)
    if p==1: m.tree(x+9,y-2,4)
def cantera(m,x,y,p):
    m.flat(x-12,y-10,x+12,y+12,DIRT,(176,166,148));m.box(x-13,y-13,0,x+5,y-6,9,ROCK,(176,170,160));m.box(x-13,y-6,0,x-6,y+4,6,ROCK,(170,164,154));m.box(x-6,y-6,0,x+3,y-2,4,ROCK,(182,176,166))
    for a,b in((0,4),(5,5),(1,9))+(((8,1),(6,9)) if p==2 else ()): m.box(x+a-1.8,y+b-1.6,0,x+a+1.8,y+b+1.6,2.8,FLAT,(200,194,182))
    m.box(x+8,y-9,0,x+9,y-8,17,FLAT,TIM);m.box(x+1,y-8.9,16,x+13,y-8.1,17.2,FLAT,TIM);m.box(x+2,y-8.7,8,x+2.5,y-8.3,16,FLAT,(214,200,170));m.box(x+.7,y-10,5,x+3.8,y-7,8,FLAT,(200,194,182))
    if p==2: m.house(x-12,y+5,x-3,y+12,7,6,'x',SG,T2,1,1,'L',False,False);m.lamp(x+10,y+9)
def almacen(m,x,y,p):
    yard(m,x,y,12,12);m.house(x-12,y-11,x+7,y+3,9 if p==1 else 14,9,'x',WD if p==1 else BR,TH if p==1 else TT,2,1,None,False,False);m.dec('L',y+3,x-2.5,0,6,7,PLANK,(92,58,38),.6);m.dec('L',y+3,x-2.5,1,5,.9,FLAT,(60,40,30),.8)
    m.crate(x+3,y+7);m.crate(x+7.5,y+7,1.9);m.crate(x+3,y+7,1.7,3.7);m.barrel(x-9,y+7);m.barrel(x-5.4,y+8)
    if p==2: m.house(x+8,y-9,x+13,y+1,9,4,'y',BR,TT,1,1,None,False,False);m.lamp(x-11,y+9)
def carpinteria(m,x,y,p):
    yard(m,x,y,12,12);m.house(x-11,y-11,x+6,y+0,9,8,'x',PL if p==2 else LG,TT if p==2 else TH,2,1,'L',True,p==2)
    for i in range(4): m.box(x-10,y+4+i*.0,i*1.1,x+1,y+8,i*1.1+.9,PLANK,(214,164,104))
    m.box(x+4,y+5,2.6,x+11,y+8,3.4,PLANK,PLK);
    for a in(4.4,9.8): m.box(x+a,y+5.4,0,x+a+.8,y+7.6,2.6,FLAT,TIM)
    m.logs(x+8,y-9,2,5)
    if p==2: m.box(x+6,y-10,0,x+12,y+0,.4,DIRT,DRT);m.gable(x+7,y-10,x+13,y+0,8,3,'y',*T2,PLANK,PLK);m.box(x+12,y-1,0,x+12.8,y-.2,8,FLAT,TIM);m.lamp(x-10,y+11)
def plaza(m,x,y,p):
    m.flat(x-13,y-13,x+13,y+13,COBBLE,(196,186,164) if p==1 else (214,202,176));m.cyl(x,y,0,2.6,6 if p==2 else 4.4,*ST,16,None,True,FLAT,(96,166,204));m.cyl(x,y,2,7,1.1,FLAT,STL,8);m.cyl(x,y,6.4,7.4,2.8,FLAT,STL,12,None,True,FLAT,(120,190,222))
    if p==2: m.cyl(x,y,7,11,.9,FLAT,STL,8);m.sph(x,y,12,1.5,GOLD,GLD);[m.tree(x+a,y+b,3.2,(96,142,62),4) for a,b in((-10,-10),(10,-10),(-10,10))]
    for a,b in((-10,9),(10,9) if p==1 else (9,10)): m.lamp(x+a,y+b)
    m.box(x+7,y-3,0,x+8.6,y+3,1.8,PLANK,PLK)
def pozo(m,x,y,p):
    m.cyl(x,y,0,3.4,3.2,*SG,12,None,True,FLAT,(46,66,92));m.box(x-3.2,y-.4,0,x-2.4,y+.4,9,FLAT,TIM);m.box(x+2.4,y-.4,0,x+3.2,y+.4,9,FLAT,TIM);m.gable(x-3.6,y-2.6,x+3.6,y+2.6,8.6,3,'x',*TT,PLANK,PLK,.8,.4);m.box(x-.3,y-.3,4,x+.3,y+.3,9,FLAT,(214,200,170))
def stall(m,x,y,c,w=4):
    m.box(x-w,y-2.4,0,x+w,y+2.4,3,PLANK,PLK);
    for a in(-w,w-.7): m.box(x+a,y+2,3,x+a+.7,y+2.7,7,FLAT,TIM)
    m.id+=1;m.quad((x-w-.8,y+3.6,6.4),(x+w+.8,y+3.6,6.4),(x+w+.8,y-2.6,9.6),(x-w-.8,y-2.6,9.6),CLOTH,c);m.tri((x+w+.8,y+3.6,6.4),(x+w+.8,y-2.6,9.6),(x+w+.8,y-2.6,6.4),CLOTH,c)
    for i,k in enumerate(((214,90,50),(236,190,84),(110,160,70))): m.sph(x-w+1.6+i*2.6,y+1.6,3.4,1,FLAT,k)
def mercado(m,x,y,p):
    m.flat(x-13,y-13,x+13,y+13,COBBLE,(190,176,150));st=((-7,-8,RED),(5,-8,BLU),(-7,2,GLD),(5,2,(80,140,86)))
    for a,b,c in(st if p==1 else st[2:]): stall(m,x+a,y+b,c)
    if p==2:
        m.box(x-12,y-12,0,x+11,y-3,13,*ST);m.gable(x-12,y-12,x+11,y-3,13,8,'x',*TT,*ST);
        for i in range(5): m.dec('L',y-3,x-9.6+i*4.4,0,2.8,7,FLAT,(86,58,44),.3);m.win('L',y-3,x-9.6+i*4.4,9,1.8,2.4,None)
        m.flag(x-.5,y-7,20,10,RED,6)
    m.crate(x-2,y+9);m.barrel(x+1.6,y+10);m.crate(x+10,y+9,1.8);m.lamp(x-11,y+11)
def monumento(m,x,y,p):
    m.box(x-6,y-6,0,x+6,y+6,2,*ST);m.box(x-4,y-4,2,x+4,y+4,7,*ST);m.box(x-3,y-3,7,x+3,y+3,8,FLAT,STL);m.cyl(x,y,8,27,1.9,FLAT,(236,228,208),10,1.5);m.box(x-2.4,y-2.4,27,x+2.4,y+2.4,28.4,FLAT,STL);m.sph(x,y,30.6,2.4,GOLD,GLD);m.box(x-.4,y-.4,33,x+.4,y+.4,37,GOLD,GLD);m.light(x+5,y+5,5,20,.6)
def puerto(m,x,y,p):
    m.house(x-13,y-9,x-3,y+3,9 if p==1 else 13,8,'y',WD if p==1 else BR,T2,2,2,'L',False,False,1 if p==1 else 2)
    m.box(x-2,y-4,1,x+16,y+0,2,PLANK,PLK);
    for i in range(4): m.box(x+1+i*4.6,y-.4,-3,x+2+i*4.6,y+.6,3.4,FLAT,TIM)
    m.crate(x+1,y-2,1.7,2);m.barrel(x-1,y+3);m.lamp(x-1,y-6)
    if p==2: m.box(x-1,y-13,0,x+.2,y-12,19,FLAT,TIM);m.box(x-1,y-12.8,18,x+9,y-12.2,19,FLAT,TIM);m.box(x+7,y-12.7,8,x+7.4,y-12.3,18,FLAT,(214,200,170));m.box(x-2,y+8,1,x+15,y+11,2,PLANK,PLK)
def herreria(m,x,y,p):
    yard(m,x,y,12,12);m.house(x-11,y-11,x+3,y+1,10,7,'x',SG,T2 if p==1 else SL,2,1,'L',False,False);m.chim(x-6,y-7,10,24,(120,104,100));m.box(x+3,y-9,0,x+12,y+2,.3,COBBLE,COB)
    m.gable(x+3,y-10,x+13,y+3,9,4,'x',PLANK,(120,82,54),PLANK,PLK);[m.box(x+12-a,y+2-b,0,x+12.8-a,y+2.8-b,9,FLAT,TIM) for a,b in((0,0),(8,0),(0,11))]
    m.box(x+5,y-8,0,x+9,y-5,4,BRICK,(120,70,60));m.box(x+5.6,y-5.4,1,x+8.4,y-4.8,3.4,FIRE,(255,140,50));m.light(x+8,y,3,26,1.1);m.box(x+7,y-1,0,x+8.4,y+.4,2,FLAT,TIM);m.box(x+6,y-1.2,2,x+9.6,y+.6,3.4,FLAT,(84,88,100))
    m.barrel(x-7,y+6);m.sph(x-1,y+7,0,2.4,ROCK,(62,58,66))
    if p==2: m.crate(x+3,y+8);m.dec('L',y+1,x-9,3,2,5,FLAT,(180,186,196),.7)
def cabana(m,x,y,p):
    if p==1: yard(m,x,y,10,10);m.house(x-9,y-8,x+7,y+4,8,10,'x',LG,TH,2,1,'L',True,False,1,False);m.logs(x+2,y+7,2,7);m.box(x-7,y+7,0,x-3,y+10,.4,FLAT,(80,70,64));m.box(x-5.8,y+8,0,x-4.2,y+9.4,1.8,FIRE,(255,150,60));m.light(x-5,y+9,2,24,.9)
    if p==2: yard(m,x,y,12,11);m.house(x-10,y-9,x+8,y+4,13,11,'x',PL,TT,3,2,'L',True,True,2);m.barrel(x+4,y+7);m.fence(x-11,y+11,x+3,y+11);m.lamp(x-7,y+8)
    if p==3: yard(m,x,y,12,12,COBBLE,COB);m.house(x-11,y-10,x+8,y+2,16,10,'x',ST,TT,3,2,'L',True,False,2);m.house(x+0,y+1,x+8,y+8,14,8,'y',ST,TT,1,1,'L',False,False,2);m.tree(x-8,y+8,3.6);m.lamp(x-3,y+9)
    if p==4:
        m.flat(x-13,y-13,x+13,y+13,COBBLE,(206,196,172));m.house(x-12,y-11,x+7,y+1,19,10,'x',ST,SL,4,2,'L',True,False,2);m.house(x+0,y+0,x+8,y+7,17,9,'y',ST,SL,1,1,'L',False,False,2);m.tower(x+8,y-10,4.2,27,ST,SL,13,2);m.tower(x-12,y+1,3.6,23,ST,SL,11,2);m.flag(x+8,y-10,39,8,RED,6);m.bush(x-6,y+8);m.bush(x-10,y+9);m.lamp(x-3,y+10)
def casasM(m,x,y,p):
    if p==1: m.house(x-12,y-11,x-1,y+0,9,8,'y',PL,TH,2,1,'L',True,True);m.house(x+1,y-5,x+12,y+6,9,8,'x',WD,TT,2,1,'L',True,False);m.bush(x-6,y+5);m.fence(x-12,y+10,x+2,y+10)
    else: m.house(x-12,y-12,x-1,y-1,15,9,'y',PL,TT,2,2,'L',True,True,2);m.house(x+1,y-9,x+12,y+2,14,8,'x',(PLASTER,(222,186,146)),T2,2,1,'L',True,True,2);m.house(x-10,y+3,x+1,y+12,9,7,'x',PL,TT,2,1,'L',True,True);m.tree(x+8,y+8,3.4)
def posada(m,x,y,p):
    yard(m,x,y,12,12,COBBLE if p==2 else DIRT,COB if p==2 else DRT);m.house(x-11,y-11,x+6,y+1,15,9,'x',PL,T2,3,2,'L',True,True,2)
    if p==2: m.house(x-11,y+1,x-3,y+10,14,8,'y',PL,T2,2,1,'L',True,True,2)
    m.box(x+8,y+1,0,x+8.8,y+1.8,10,FLAT,TIM);m.box(x+4,y+1.2,9,x+8.8,y+1.7,9.8,FLAT,TIM);m.dec('L',y+1.5,x+6,5,3,3.8,FLAT,GLD,.3)
    m.box(x+3,y+6,2,x+10,y+8,2.8,PLANK,PLK);m.barrel(x+10,y+3.6);m.barrel(x+10,y-1);m.barrel(x+10.4,y+1.4,0);m.lamp(x+1,y+9)
def jardines(m,x,y,p):
    m.flat(x-11,y-11,x+11,y+11,GRASS,(120,164,74));m.flat(x-1.5,y-11,x+1.5,y+11,COBBLE,(214,202,176),.3);m.flat(x-11,y-1.5,x+11,y+1.5,COBBLE,(214,202,176),.3);m.cyl(x,y,0,2.2,3.2,*ST,12,None,True,FLAT,(110,180,214));
    for a in(-1,1):
        for b in(-1,1):
            m.tree(x+a*8,y+b*8,2.8,(80,134,62),3)
            for k,c in enumerate(((226,96,120),(244,206,90),(236,236,244),(170,120,200))): m.sph(x+a*(3+k*1.7),y+b*3.4,1,.9,FLAT,c)
    m.lamp(x+3,y+5)
def taller(m,x,y,p):
    yard(m,x,y,12,12);m.house(x-11,y-11,x+8,y+0,9 if p==1 else 15,8,'x',PL,TT,3,1,'L',True,True,1 if p==1 else 2);stall(m,x-5,y+7,(140,90,150),4);m.cyl(x+3,y+7,0,4,1.6,FLAT,(196,110,74),8,1);m.cyl(x+7,y+8,0,3,1.3,FLAT,(214,160,90),8,.8);m.crate(x+9,y+4,1.8)
    if p==2: m.lamp(x+10,y+10)
def casasA(m,x,y,p):
    if p==1: m.house(x-12,y-11,x-2,y-1,7,8,'y',LG,TH,1,1,'L',False,False,1,False);m.house(x+2,y-3,x+11,y+7,7,7,'x',LG,TH,1,1,'L',True,False,1,False);m.logs(x-9,y+5,2,6)
    else: m.house(x-12,y-12,x-2,y-2,9,8,'y',PL,TT,2,1,'L',True,True);m.house(x+1,y-9,x+12,y+1,9,8,'x',PL,TH,2,1,'L',True,True);m.house(x-8,y+3,x+4,y+12,8,7,'x',WD,TT,2,1,'L',False,False);m.bush(x+9,y+6)
def telar(m,x,y,p):
    yard(m,x,y,12,12);m.house(x-11,y-11,x+7,y+0,9 if p==1 else 15,8,'x',PL if p==1 else BR,TT,3,1,'L',True,p==1,1 if p==1 else 2)
    for i,c in enumerate((RED,(236,226,200),BLU,(214,160,70))): X=x-9+i*5;m.box(X,y+7,0,X+.5,y+7.5,7,FLAT,TIM);m.dec('L',y+7.3,X+2.3,1.6,3.8,5,FLAT,c,.2)
    m.box(x+11,y+7,0,x+11.5,y+7.5,7,FLAT,TIM);m.box(x-9,y+7,6.6,x+11.5,y+7.4,7.2,FLAT,TIM)
    if p==2: m.lamp(x+10,y+2)
def panaderia(m,x,y,p):
    yard(m,x,y,12,12);m.house(x-11,y-9,x+4,y+3,9 if p==1 else 15,8,'x',PL,TT if p==2 else TH,2,1,'L',True,True,1 if p==1 else 2);m.box(x+5,y-8,0,x+12,y+0,5,BRICK,(186,120,90));m.sph(x+8.5,y-4,5,4,BRICK,(186,120,90),.7);m.dec('L',y+0,x+8.5,1,3,2.6,FIRE,(255,150,60),.4);m.light(x+8,y+4,2,20,.8);m.chim(x+10,y-6,6,14)
    m.box(x+1,y+7,0,x+9,y+10,3,PLANK,PLK);[m.sph(x+2.4+i*2.4,y+8.6,3.4,1.1,FLAT,(218,156,84)) for i in range(3)];m.barrel(x-8,y+7)
    if p==2: m.dec('L',y+3,x-10,6,2.6,2.6,FLAT,GLD,1.4)
def fundicion(m,x,y,p):
    yard(m,x,y,12,12,COBBLE,(120,114,112));m.house(x-12,y-11,x+3,y+1,11,7,'x',BR,SL,2,1,'L',False,False);m.box(x+4,y-10,0,x+12,y-2,14,*SG);m.cyl(x+8,y-6,14,28 if p==1 else 33,2.8,BRICK,(140,86,72),10,2.2);m.dec('L',y-2,x+8,1,4,4.6,FIRE,(255,130,44),.4);m.light(x+8,y+3,3,30,1.2)
    if p==2: m.cyl(x-8,y-6,16,28,2.2,BRICK,(140,86,72),10,1.8)
    m.sph(x-6,y+7,0,3.2,ROCK,(56,52,60),.8);m.box(x+3,y+6,0,x+10,y+9,2.4,FLAT,(150,158,170));m.lamp(x-1,y+9)
WL=[(-8,234),(34,246),(78,251),(118,252)];WR=[(146,252),(196,251),(240,247),(276,238)]
def wseg(m,a,b,h,t,mat,col,cr=0,zb=0):
    m.id+=1;ax,ay=wpos(*a);bx,by=wpos(*b);dx,dy=bx-ax,by-ay;l=math.hypot(dx,dy);nx,ny=-dy/l*t,dx/l*t
    if nx+ny<0:nx,ny=-nx,-ny
    m.quad((ax+nx,ay+ny,zb),(bx+nx,by+ny,zb),(bx+nx,by+ny,h),(ax+nx,ay+ny,h),mat,col);m.quad((ax,ay,zb),(bx,by,zb),(bx,by,h),(ax,ay,h),mat,col);m.quad((ax,ay,h),(bx,by,h),(bx+nx,by+ny,h),(ax+nx,ay+ny,h),mat,col)
    m.tri((bx,by,zb),(bx+nx,by+ny,zb),(bx+nx,by+ny,h),mat,col)
    m.tri((bx,by,zb),(bx,by,h),(bx+nx,by+ny,h),mat,col)
    if cr:
        n=max(1,int(l//cr))
        for i in range(n):
            p=(i+.15)/n;q=(i+.65)/n;f=lambda r:(a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r)
            wseg(m,f(p),f(q),h+2.8,t*.5,FLAT,col,0,h)
def muralla(m,x,y,p):
    for W_ in(WL,WR):
        for a,b in zip(W_,W_[1:]):
            if p==1:
                ax,ay=wpos(*a);bx,by=wpos(*b);n=int(math.hypot(bx-ax,by-ay)/2.3)
                for i in range(n+1): X=ax+(bx-ax)*i/n;Y=ay+(by-ay)*i/n;m.cyl(X,Y,0,8+(i%3)*.8,1.15,FLAT,((158,112,70),(144,100,62),(168,122,78))[i%3],6);m.cone(X,Y,8+(i%3)*.8,2,1.15,FLAT,(196,150,98),6)
            else: wseg(m,a,b,10 if p==2 else 14,3.4 if p==2 else 4.4,STONE,STO if p==2 else STL,4.2)
    c=(SG,SG,ST)[p-1];h=(13,17,23)[p-1]
    for sx in(118,146):
        X,Y=wpos(sx,252.5)
        if p==1: m.box(X-2,Y-2,0,X+2,Y+2,h,*LG);m.hip(X-2,Y-2,X+2,Y+2,h,4,*TH,1)
        else: m.cyl(X,Y,0,h,5.4 if p==3 else 4.6,*c,14);[m.box(X+4.2*math.cos(a)-1,Y+4.2*math.sin(a)-1,h,X+4.2*math.cos(a)+1,Y+4.2*math.sin(a)+1,h+2.6,FLAT,c[1]) for a in np.arange(8)*math.pi/4]
        m.lamp(X+6,Y+4)
    if p>1: wseg(m,(120,252),(144,252),h-3,4.4,STONE,c[1],4,9.5);X,Y=wpos(132,252);m.flag(X,Y,h-1,11,RED,6)
def torres(m,x,y,p,wl=2):
    for sx,sy in((34,246),(78,251),(196,251),(240,247),(274,239)):
        X,Y=wpos(sx,sy);h=22;m.tower(X,Y,5,h,ST if p==3 else SG,TT,11,1);m.flag(X,Y,h+10,8,BLU,5)
F={k:globals()[k] for k in PAR}
def make(k,p):
    m=M();l,sx,sy,_=PAR[k];x,y=wpos(sx,sy);F[k](m,x,y,p);return m
