import base64,html,json,io,os,re
import numpy as np
from PIL import Image
from mapa import img
R='/home/claude/cbparfums-links/assets/'
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
P=json.load(open('perf.json'))
brl=lambda v:'R$ '+f'{v:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
MAO={'Khamrah':['Doce e quente. Lembra uma sobremesa com canela.','À noite, num encontro, numa festa ou em dia frio.','Se você gosta de perfume doce e aconchegante.'],
'Liquid Brun':['Doce e cremoso. Lembra castanha caramelada com canela.','À noite, num encontro ou em dia frio.','Se você quer um perfume doce, mas sem exagero.'],
'1 Million Elixir':['Doce e forte. Começa lembrando maçã e termina lembrando baunilha.','À noite, numa festa, na balada ou em dia frio.','Se você gosta de chamar atenção quando chega.']}
CH=json.load(open('familias.json'))
def e_junta(l): return l[0] if len(l)==1 else ', '.join(l[:-1])+' e '+l[-1]
def textos(p):
    if p['n'] in MAO: return MAO[p['n']]
    f=[x for x in p['fam'] if x in CH] or ['Amadeirado']
    a=CH[f[0]][0]+'.'+(f' Também tem um lado {CH[f[1]][1]}.' if len(f)>1 else '')
    oc=p['oc']; oc=oc[0].upper()+oc[1:]+'.'
    return [a,oc,'Se você gosta de perfume '+CH[f[0]][2]+'.']
PIR={}; SOLTO=set()
for f in('pir1.txt','pir2.txt'):
    for l in open(f):
        n,*r=l.rstrip('\n').split('|')
        if r[0]=='*': SOLTO.add(n); r=r[1:]   # a marca nao divide em fases
        PIR[n]=[[x.strip() for x in q.split(',')] for q in r]
usa=set(); D=[]
for p in P:
    vistos=set(); cena=[]
    for q in PIR[p['n']]:
        linha=[]
        for n in q:
            k=img(n)
            if k and k not in vistos and len(linha)<2: linha.append([k,n[0].upper()+n[1:]]); vistos.add(k)
        if not linha:  # a unica imagem ja apareceu em outra fase: repete
            linha=[[img(n),n[0].upper()+n[1:]] for n in q if img(n)][:1]
        cena.append(linha)
    if p['n'] in SOLTO:   # espalha as notas pelas tres faixas, sem nome de fase
        t=[]
        for n in PIR[p['n']][0]:
            k=img(n)
            if k and k not in [y[0] for y in t]: t.append([k,n[0].upper()+n[1:]])
        cena=[t[0:2],t[2:4],t[4:6]] if len(t)>4 else [t[0:2],[],t[2:4]] if len(t)==4 else [t[0:2],t[2:3],[]]
    lista=[[[img(n) or '',n[0].upper()+n[1:]] for n in q] for q in PIR[p['n']]]
    usa|={k for q in lista for k,_ in q if k}
    a=np.asarray(Image.open(R+f"img/{p['s']}.webp").convert('RGB')).astype(float); bg=np.median(np.vstack([a[:4].reshape(-1,3),a[:,:4].reshape(-1,3)]),axis=0)
    a=np.clip(a*255/bg,0,255); k=a.min(2,keepdims=True); a=a+(255-a)*np.clip((k-243)/7,0,1)
    xs=np.where((255-a.min(2)>18).sum(0)>3)[0]; wr=(xs.max()-xs.min())/a.shape[1]; escala=round(max(.6,min(.82,172/(300*wr))),2)
    im=Image.fromarray(a.astype('uint8')); im=im.resize((420,504),Image.LANCZOS) if im.width>420 else im
    buf=io.BytesIO(); im.save(buf,'WEBP',quality=82,method=6)
    D.append([p['n'],p['m'],p['t'],brl(p['p']),base64.b64encode(buf.getvalue()).decode(),cena,lista,textos(p),escala,int(p['n'] in SOLTO)])
css=open('p.css').read()
for k in('cg-500','cg-600','inter'): css=css.replace('@@'+k+'@',b64(R+'fonts/'+k+'.woff2'))
css+=open('p2.css').read()+''.join(f'.i-{k}{{background-image:url(data:image/webp;base64,{b64(f"ing/{k}.webp")})}}' for k in sorted(usa))
o=open('p2.html').read().replace('@@CSS',css).replace('@@DADOS',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
open('index.html','w').write(o); print(len(o)//1024,'KB',len(D),'perfumes',len(usa),'ingredientes')
