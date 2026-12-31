"""Versão 4: "Ver por dentro" (notas saindo de trás do frasco), "É pra você?", fotos nítidas, letra maior e textos do Google no tamanho certo.
Só entra com --v4 (prévia) até o Caio aprovar."""
import hashlib, html, json, os, re, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
NOTAS = os.path.join(os.path.dirname(AQUI), "notas")
V4 = os.path.join(AQUI, "v4")
sys.path.insert(0, NOTAS)
from mapa import img as nota_img  # nota -> imagem do ingrediente
E = lambda s: html.escape(str(s), quote=True)
CH = json.load(open(os.path.join(NOTAS, "familias.json")))
MAO = {"Khamrah": ["Doce e quente. Lembra uma sobremesa com canela.", "À noite, num encontro, numa festa ou em dia frio.", "Se você gosta de perfume doce e aconchegante."],
       "Liquid Brun": ["Doce e cremoso. Lembra castanha caramelada com canela.", "À noite, num encontro ou em dia frio.", "Se você quer um perfume doce, mas sem exagero."],
       "1 Million Elixir": ["Doce e forte. Começa lembrando maçã e termina lembrando baunilha.", "À noite, numa festa, na balada ou em dia frio.", "Se você gosta de chamar atenção quando chega."]}
FASES = [("Topo", "o primeiro cheiro, logo que borrifa"), ("Coração", "a cara do perfume, depois de uns minutos"), ("Fundo", "o que fica na pele por horas")]
PIR, SOLTO = {}, set()
for _f in ("pir1.txt", "pir2.txt"):
    for _l in open(os.path.join(NOTAS, _f)):
        _n, *_r = _l.rstrip("\n").split("|")
        if _r[0] == "*":
            SOLTO.add(_n)
            _r = _r[1:]
        PIR[_n] = [[x.strip() for x in q.split(",")] for q in _r]
cap = lambda n: n[0].upper() + n[1:]


def frasco(slug):
    f = os.path.join(V4, "frascos", slug + ".webp")
    return f if os.path.exists(f) else None


def escala(slug):
    """Quanto o frasco encolhe quando abre, para as notas caberem dos lados."""
    a = np.asarray(Image.open(frasco(slug)).getchannel("A"))
    xs = np.where((a > 40).sum(0) > 3)[0]
    larg = (xs.max() - xs.min()) / a.shape[1]
    return round(max(.55, min(.82, .56 / larg)), 2)


def textos(p, fam_nome):
    if p["nome"] in MAO:
        return MAO[p["nome"]]
    f = [fam_nome[x] for x in p["familias"][:3] if fam_nome[x] in CH] or ["Amadeirado"]
    a = CH[f[0]][0] + "." + (f" Também tem um lado {CH[f[1]][1]}." if len(f) > 1 else "")
    oc = p["ocasiao"]
    return [a, cap(oc) + ".", "Se você gosta de perfume " + CH[f[0]][2] + "."]


def cena(nome):
    if nome in SOLTO:
        t = []
        for n in PIR[nome][0]:
            k = nota_img(n)
            if k and k not in [y[0] for y in t]:
                t.append((k, cap(n)))
        return [t[0:2], t[2:4], t[4:6]] if len(t) > 4 else [t[0:2], [], t[2:4]] if len(t) == 4 else [t[0:2], t[2:3], []]
    out, vistos = [], set()
    for q in PIR[nome]:
        l = []
        for n in q:
            k = nota_img(n)
            if k and k not in vistos and len(l) < 2:
                l.append((k, cap(n)))
                vistos.add(k)
        out.append(l or [(nota_img(n), cap(n)) for n in q if nota_img(n)][:1])
    return out


def ing_url(k, base):
    v = hashlib.md5(open(os.path.join(V4, "ing", k + ".webp"), "rb").read()).hexdigest()[:6]
    return f"{base}assets/ing/{k}.webp?v={v}"


GIRO = [-8, 6, -6, 10, -10, 8]


def palco(p, base, src):
    nome = p["nome"]
    lis, j = "", 0
    for f, q in enumerate(cena(nome)):
        y = [19, 51.5, 84][f]
        if nome not in SOLTO:
            lis += f'<li class="fase" style="top:{[3, 35.5, 68][f]}%">{FASES[f][0]}</li>'
        for k, (im, n) in enumerate(q):
            x = 85 if (len(q) < 2 and f == 1) or k else 15
            lis += (f'<li class="ing" style="left:{x}%;top:{y}%;--dx:{50 - x};--dy:{50 - y};--r:{GIRO[j]}deg;--d:{j * 70}ms;--b:{4.6 + j * .45:.2f}s">'
                    f'<span class="bob"><img class="pic" src="{ing_url(im, base)}" alt="" width="116" height="116" decoding="async"></span><b>{E(n)}</b></li>')
            j += 1
    return f"""<div class="pdp-media palco" id="palco" data-perfume="{E(nome)}"><div class="cena"><img class="frasco" style="--s:{escala(p['slug'])}" src="{src}" alt="Frasco do perfume {E(nome)}, de {E(p['marca'])}" width="600" height="720" fetchpriority="high"><ul id="notas-cena" aria-hidden="true">{lis}</ul></div>
 <button class="abrir" type="button" id="abrir" aria-expanded="false" aria-controls="notas-cena">Ver por dentro</button></div>"""


def pra_voce(p, fam_nome):
    t = textos(p, fam_nome)
    return f"""<section class="pv" aria-labelledby="t-pv"><h2 id="t-pv">É pra você?</h2>
  <dl class="comb"><div><dt>Como é o cheiro</dt><dd>{E(t[0])}</dd></div><div><dt>Quando usar</dt><dd>{E(t[1])}</dd></div><div><dt>Combina com você</dt><dd>{E(t[2])}</dd></div></dl></section>"""


def piramide(p, base):
    nome = p["nome"]
    li = lambda n: (lambda k: f'<li>{f"<img src={chr(34)}{ing_url(k, base)}{chr(34)} alt={chr(34)}{chr(34)} width={chr(34)}38{chr(34)} height={chr(34)}38{chr(34)} loading={chr(34)}lazy{chr(34)}>" if k else ""}{E(cap(n))}</li>')(nota_img(n))
    if nome in SOLTO:
        linhas = f'<div><dt>Notas <span>este não tem a divisão em topo, coração e fundo</span></dt><dd><ul class="mini">{"".join(li(n) for n in PIR[nome][0])}</ul></dd></div>'
    else:
        linhas = "".join(f'<div><dt>{FASES[f][0]} <span>{FASES[f][1]}</span></dt><dd><ul class="mini">{"".join(li(n) for n in q)}</ul></dd></div>' for f, q in enumerate(PIR[nome]))
    return f'<section class="pv" aria-labelledby="t-pir"><h2 id="t-pir">O que tem dentro</h2><dl class="pir">{linhas}</dl></section>'


# ---------------------------------------------------------------- Google: título até 60 letras, descrição até 155
def titulo(t):
    s = " | C&B Parfums"
    if len(t) <= 60 or not t.endswith(s):
        return t
    c = t[:-len(s)]
    if len(c) > 60:
        c = c.replace(": qual escolher?", "?")
    return c + " | C&B" if len(c) + 6 <= 60 else c


def descricao(d, lim=155):
    if len(d) <= lim:
        return d
    m = re.match(r"(.*?)( Notas: )(.*?)(\. Melhor preço conferido: R\$ [\d.,]+\.)?$", d)
    fim = ""
    if m and m.group(4):
        fim = m.group(4)[1:].replace(" Melhor preço conferido:", " Menor preço:")
        ini, ns = m.group(1), m.group(3).rstrip(".").split(", ")
        while ns and len(ini + " Notas: " + ", ".join(ns) + "." + fim) > lim:
            ns.pop()
        d2 = (ini + (" Notas: " + ", ".join(ns) + "." if len(ns) > 1 else "") + fim)
        if len(d2) <= lim:
            return d2
        d = ini
    fr = re.split(r"(?<=[.!?:]) ", d)
    while len(fr) > 1 and len(" ".join(fr)) > lim - len(fim):
        fr.pop()
    d = " ".join(fr)
    if len(d) > lim - len(fim):
        d = d[:lim - len(fim) - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return d.rstrip(":") + fim


# ---------------------------------------------------------------- letra: nada de texto menor que 14 px (fora o logo)
def css(txt):
    def f(m):
        v = float(m.group(1))
        if v >= .875 or v <= .64:
            return m.group(0)
        return "font-size:.875rem"
    linhas = [l if l.startswith(".logo") else re.sub(r"font-size:(0?\.\d+)rem", f, l) for l in txt.split("\n")]
    return "\n".join(linhas).replace(".cmp-table tbody th{font-size:.62rem", ".cmp-table tbody th{font-size:.8rem") + open(os.path.join(V4, "v4.css")).read()
