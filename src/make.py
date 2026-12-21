import json,subprocess,re,sys
sys.path.insert(0,'/home/claude/art')
s=''.join(open(f'/home/claude/src/{f}').read() for f in ('a_data.js','b_events.js','c_engine.js','d_ui.js','e_pages.js'))
m=json.load(open('/home/claude/art/meta.json'));src=open('/home/claude/art/build.py').read();ns={};exec(src[src.index('PAR={'):src.index('WD=')],ns);PAR=ns['PAR']
s=s.replace('@LAY@',json.dumps(m['L'],separators=(',',':'))).replace('@RECT@',json.dumps([m['R'][str(i)] for i in range(7)],separators=(',',':')))
s=s.replace('@PAR@','{'+','.join(f"{k}:[{v[1]},{v[2]}{',1' if k in('castillo','catedral','maravilla') else ''}]" for k,v in PAR.items())+'}')
w=open('/home/claude/art/way.txt').read().split()
s=s.replace('@WAY@',w[0]).replace('@MEAD@',w[1])
sh=json.load(open('/home/claude/art/sha.json'))
for a,b in zip('DNSM','dnsm'): s=s.replace(f'@{a}@',sh[b])
open('/home/claude/kingdom/widget.js','w').write(s);print(len(s.encode()))
hdr='''// KINGDOM. Codigo compactado (limite de 64 KB). Fuente legible: github.com/jjrmanzanera/terrarium-assets, rama kingdom, carpeta src.
// NO cambiar entre versiones: ctx.state.g y u, "hosts", ids de edificios. Conservan la partida. Migraciones en fix().
'''

def pack(s):
    # width: A, height: B, [frameAlign: "leading",] offset: { x: C, y: D }  ->  ...ps(C, D, A, B)
    def expr(i):
        d=0;j=i;q=None
        while True:
            c=s[j]
            if q:
                if c==q and s[j-1]!='\\': q=None
            elif c in '"`': q=c
            elif c in '([{': d+=1
            elif c in ')]}':
                if d==0: return j
                d-=1
            elif c==',' and d==0: return j
            j+=1
    out='';i=0;n=0
    while True:
        k=s.find('width: ',i)
        if k<0: break
        if s[k-1] not in ' {': out+=s[i:k+7];i=k+7;continue
        a=expr(k+7);rep=None
        if s.startswith(', height: ',a):
            b=expr(a+10);j=b;fn='ps'
            if s.startswith(', frameAlign: "leading"',b): j=b+len(', frameAlign: "leading"');fn='bx'
            if s.startswith(', offset: { x: ',j):
                x0=j+len(', offset: { x: ');x1=expr(x0)
                if s.startswith(', y: ',x1):
                    y1=expr(x1+5);A,B,C,D=s[k+7:a],s[a+10:b],s[x0:x1],s[x1+5:y1].strip()
                    if s[y1]=='}': rep=f'...{fn}({C}, {D}, {A}, {B})';e=y1+1
        if rep: out+=s[i:k]+rep;i=e;n+=1
        else: out+=s[i:k+7];i=k+7
    s=out+s[i:];print('packed',n)
    for w,v in (('semibold','_sb'),('medium','_md'),('regular','_rg'),('leading','_ld'),('trailing','_tr'),('infinity','_in'),('topLeading','_tl'),('bottom','_bo')):
        s=re.sub(r'(?<=[ (,\[:])"'+w+r'"(?=[ ,)}\]:;])(?! ?:)',v,s)
    return 'const [_sb, _md, _rg, _ld, _tr, _in, _tl, _bo] = "semibold medium regular leading trailing infinity topLeading bottom".split(" ");\n'+s
i=s.index('// ---------- DIBUJO');j=s.index('const ps =');k=s.index('BRZ =')
s=pack(s[:0]+s) if False else s
h,t=s[:s.index('const at = (')],s[s.index('const at = ('):]
s=h+'\n'+pack(t)
open('/home/claude/src/full.js','w').write(s)
subprocess.run(['npx','terser','full.js','-o','min.js','-c','passes=3,unsafe_arrows=true,toplevel=true,pure_getters=true,ecma=2020','-m','toplevel=true','--ecma','2020','-f','ascii_only=false,max_line_len=2000'],cwd='/home/claude/src',check=True)
x=hdr+open('/home/claude/src/min.js').read();open('/home/claude/kingdom/widget.js','w').write(x);print('min',len(x.encode()))
