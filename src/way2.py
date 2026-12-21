from gen import *
icons()
rnd=random.Random(3)
def clear(x,y): return not any(ty>y-2 and ty-20<y and abs(tx-x)<7 for tx,ty,l,*_ in TR if l>1)
c=[(x,y) for y in range(112,243) for x in range(6,262) if rd(x,y)<-1 and rv(x,y)>20 and clear(x,y) and all(abs(x-px)/20+abs(y-py)/10>1 for k,(l,px,py,_) in PAR.items() if k not in('muralla','torres','pozo'))]
rnd.shuffle(c);pts=[]
for x,y in c:
    if all(abs(x-a)+2*abs(y-b)>11 for a,b in pts): pts.append((x,y))
print(len(pts),''.join(f'{x:03d}{y:03d}' for x,y in pts))
g=[];c=[(x,y) for y in range(118,240) for x in range(8,262) if rd(x,y)>4 and rv(x,y)>20 and clear(x,y) and all(abs(x-px)/20+abs(y-py)/10>1 for k,(l,px,py,_) in PAR.items() if k not in('muralla','torres','pozo'))]
rnd.shuffle(c)
for x,y in c:
    if all(abs(x-a)+2*abs(y-b)>24 for a,b in g): g.append((x,y))
print(len(g),''.join(f'{x:03d}{y:03d}' for x,y in g))
