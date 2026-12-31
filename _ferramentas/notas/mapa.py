import json,re,collections,unicodedata
MAPA=[('baunilha',r'baunilha'),('canela',r'^canela'),('tamara',r'^t[âa]mara'),('cafe',r'^caf[ée]'),('praline',r'pralin[éê]|caramelo|toffee|avel[ãa]|castanha'),
('chocolate',r'chocolate|cacau'),('coco',r'coco$'),('pessego',r'^p[êe]ssego'),('manga',r'^manga'),('maracuja',r'^maracuj'),('abacaxi',r'^abacaxi'),('pera',r'^pera'),
('maca_verde',r'ma[çc][ãa] (verde|granny)'),('maca',r'^ma[çc][ãa]'),('cereja',r'^cereja'),('frutas_vermelhas',r'framboesa|groselha preta|cassis|frutas vermelhas|bagas vermelhas'),
('bergamota',r'^bergamota'),('limao',r'lim[ãa]o(?! caviar)|^c[íi]tricos'),('toranja',r'toranja|laranja sangu'),('laranja',r'^laranja|mandarina|tangerina'),
('flor_laranjeira',r'flor de laranjeira|n[ée]roli'),('jasmim',r'^jasmim(?!-manga)'),('rosa',r'^rosa|bot[ãa]o de rosa'),('lirio',r'^l[íi]rio( branco)?$'),('iris',r'[íi]ris'),('lavanda',r'^lavanda'),
('gengibre',r'^gengibre'),('cardamomo',r'^cardamomo'),('pimenta_rosa',r'^pimenta rosa'),('menta',r'^menta|^hortel'),('patchouli',r'^patchouli'),
('fava_tonka',r'fava tonka|cumarina'),('couro',r'^couro|camur[çc]a'),('ambar',r'[âa]mbar(?!ada)|ambroxan|benjoim|l[áa]dano|incenso|ol[íi]bano|elemi|styrax'),
('agua',r'marinh|aqu[áa]tic|oz[ôo]nic|aquosas|salgadas'),('folha',r'ch[áa] verde|^s[áa]lvia|notas verdes|manjeric|louro|folha de violeta|match[áa]|ch[áa] branco'),
('mel',r'^mel(?!ão)'),('figo',r'^figo|flor de figueira'),('ameixa',r'^ameixa'),('gardenia',r'^gard[êe]nia'),('acafrao',r'^a[çc]afr[ãa]o'),('violeta',r'^violeta'),
('pimenta_preta',r'^pimenta[ -]preta|^pimenta$|pimenta-do-reino'),('vetiver',r'^vetiver'),('amendoa',r'^am[êe]ndoa'),
('almiscar',r'^alm[íi]scar'),('lichia',r'^lichia'),('peonia',r'^pe[ôo]nia'),('jasmim_manga',r'^jasmim-manga'),('anis',r'^anis|erva-doce'),('noz_moscada',r'^noz-moscada'),('tuberosa',r'^tuberosa'),('geranio',r'^ger[âa]nio|pelarg[ôo]nio'),('fruta_milagre',r'fruta do milagre'),
('madeira',r'cedro|s[âa]ndalo|madeira|oud|guaiaco|b[ée]tula|carvalho$|cipreste|pau-rosa')]
APROX=[('jasmim',r'^flores brancas'),('rosa',r'florais|p[ée]talas de rosa|leite de rosas'),('manga',r'^frutas tropicais|^frutas$|frutadas'),('canela',r'^especiarias|especiadas'),
('folha',r'herbais|aromáticas|^petitgrain'),('praline',r'^notas doces|^açúcar'),('limao',r'^cidra|torta de limão'),('bergamota',r'^lima$|limão caviar'),('ambar',r'^mirra'),
('madeira',r'cashmeran'),('lirio',r'lírio-do-brejo'),('maca',r'licor de maçã'),('abacaxi',r'abacaxi')]
def img(n):
    n=n.strip().lower()
    r=_img(n)
    return r or next((k for k,x in APROX if re.search(x,n)),None)
def _img(n):
    if n in('musgo de carvalho',): return None
    if n=='madeira de coco': return 'madeira'
    if n=='madeira de âmbar' or 'ambarada' in n: return 'madeira'
    if n=='flor de laranjeira': return 'flor_laranjeira'
    return next((k for k,r in MAPA if re.search(r,n)),None)
if __name__=='__main__':
    c=json.load(open('/home/claude/cbparfums-links/assets/catalogo.json'))
    d=collections.Counter(); falta=collections.Counter(); ruins=[]
    for p in c:
        ns=[x.strip() for x in p['nt'].split(',')]; ok={}
        for n in ns:
            k=img(n)
            if k: ok.setdefault(k,n)
            else: falta[n.lower()]+=1
        d[len(ok)]+=1
        if len(ok)<3: ruins.append((p['n'],len(ok),p['nt']))
    print(sorted(d.items())); print(falta.most_common(30)); [print(*r) for r in ruins]
