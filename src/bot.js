const K=require('./simtest.js')();const H=3600e3;
function bot(seed,perDay,days,verbose){let t=1.8e12,g=K.newGame(t,seed),st={1:0},mins=1e9,low=0;
 for(let d=0;d<days;d++)for(let s=0;s<perDay;s++){t+=24*H/perDay;K.advance(g,t);
  mins=Math.min(mins,...g.r);if(g.r[2]<1&&g.r[6]<1)low++;
  if(g.ev){const e=K.EV.find(x=>x[0]===g.ev),o=e[7].find(o=>K.EV&&o[1].split(' ').every(x=>{const m=x.match(/^([A-Z])-(\d+)/);return !m||g.r[K.RK.indexOf(m[1])]>=+m[2]}));if(o){K.fx(g,o[1]);g.ev=0}}
  if(K.ready(g)){g.s++;st[g.s]=(d+s/perDay).toFixed(1);if(verbose)console.log('ETAPA',g.s,'dia',st[g.s],'pop',g.p.toFixed(0),g.r.map(x=>Math.round(x)).join(' '))}
  if(!g.rq){const need=['ing','arq','edu','frt'];const l=K.TEC.filter(x=>!K.tecLock(g,x)&&K.can(g,K.tecCost(g,x)));if(l[0]){const x=l.sort((a,b)=>need.includes(b.id)-need.includes(a.id))[0];K.pay(g,K.tecCost(g,x));g.rq=[x.id,x.h*3600,x.h*3600]}}
  if(!g.ex&&g.s>1){const L=K.land(g),i=L.findIndex((l,i)=>!g.tr[i]&&l.s<=g.s&&K.can(g,l.c));if(i>=0){K.pay(g,L[i].c);g.ex=[i,L[i].h*3600,L[i].h*3600]}}
  if(g.ct&&g.r[g.ct.k]>=g.ct.q){g.r[g.ct.k]-=g.ct.q;g.r[3]+=g.ct.o;g.rep+=3;g.tot++;g.ct=0}
  for(let n=0;n<8;n++){const id=K.advise(g);if(!id)break;K.build(g,id)}
  // vender excedente / comprar lo que falta
  if(g.s>1)for(const k of [0,1,2,4,5,6,7,8,9,10,11,13,14]){let n=0;while(g.r[k]>K.cap(g,k)*.8&&n++<4&&g.r[k]>=K.lot(g,k)){g.r[k]-=K.lot(g,k);g.r[3]=Math.min(K.cap(g,3),g.r[3]+K.sellP(g,k));g.pr[k]*=.92}}
  if(g.s>1){const w=K.goals(g).filter(x=>x[2]&&!x[1]).map(x=>x[2]).filter(id=>!K.lockOf(g,id));for(const id of w.slice(0,2)){const c=K.priceOf(g,id);for(const k in c){let n=0;while(+k!==3&&g.r[k]<c[k]&&n++<6&&g.r[3]>K.buyP(g,k)*2){g.r[3]-=K.buyP(g,k);g.r[k]+=K.lot(g,k);g.pr[k]*=1.06}}}}
  if(verbose&&s==0&&(d<8||d%7==0))console.log('d'+d,'s'+g.s,'p',g.p.toFixed(1)+'/'+K.housing(g),'pros',g.pros.toFixed(0),'r',g.r.map(x=>Math.round(x)).join(' '),'cap',K.cap(g,0),'w',JSON.stringify(g.w),'q',g.q.map(q=>q[0]+q[1]).join(','))}
 return{st,mins,low,g}}
if(process.argv[2]==='v'){const r=bot(4242,2,+process.argv[3]||60,true);console.log(r.st,r.mins,r.low,K.goals(r.g).filter(x=>!x[1]).map(x=>x[0]))}
else for(const s of[1,2,3,99,777]){const r=bot(s,2,200);console.log(s,JSON.stringify(r.st),'min',r.mins.toFixed(2),'hambre',r.low,'pop',r.g.p.toFixed(0),'logros',r.g.ac.length,'estado',JSON.stringify(r.g).length)}
module.exports=bot;
