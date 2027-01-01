"""Gera o site premium da C&B Parfums (HTML estático para o GitHub Pages).

Uso:
  python3 _ferramentas/novo_site/gerar.py            -> publica na raiz do repositório (site oficial)
  python3 _ferramentas/novo_site/gerar.py --previa   -> publica em /novo/ (prévia, fora do Google)

Dados:
  _ferramentas/site/build.py     perfumes, links, vendedores, inspirações, ocultos
  _ferramentas/site/precos.json  preço de cada link na última conferência (registrar_precos.py)
  _ferramentas/site/historico.json
"""
import base64, hashlib, html, io, json, os, re, shutil, sys, unicodedata
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
FERR = os.path.dirname(AQUI)
REPO = os.path.dirname(FERR)
SITE = os.path.join(FERR, "site")
PREVIA = "--previa" in sys.argv
# True = Amazon só com o botão "Ver preço na Amazon", sem número digitado (regra do Programa de Associados). Esperando o ok do Caio.
V4 = "--v4" in sys.argv or os.path.exists(os.path.join(AQUI, "V4_NO_AR"))  # versão 4 inteira: só com --v4 (prévia) até o ok; aprovada = criar o arquivo V4_NO_AR
AMZ_BOTAO = V4 or "--amazon-botao" in sys.argv
AMZ_PAG = V4 or "--amazon-pagina" in sys.argv
BASE = "/novo/" if PREVIA else "/"
OUT = os.path.join(REPO, "novo") if PREVIA else REPO
DOMINIO = "https://cbparfumss.com.br"
GA_ID = "G-FQLYYB85L4"  # cole aqui o ID do Google Analytics 4 (ex.: "G-ABC123XYZ") para medir visitas e cliques
INSTAGRAM = "https://www.instagram.com/cbparfumss/"
TIKTOK = "https://www.tiktok.com/@cbparfumss"
WHATSAPP = "https://whatsapp.com/channel/0029Vb9XDcrLY6d2NzUaLu0r"
ZAP = "canal"  # como o site chama o WhatsApp: "canal" ou "grupo" (ao trocar o link acima, trocar aqui também)
OFERTA_MIN = 20  # % mínimo para entrar em "ofertas"

E = lambda s: html.escape(str(s), quote=True)
if V4:
    sys.path.insert(0, AQUI)
    import dentro

# ---------------------------------------------------------------- dados
_src = open(os.path.join(SITE, "build.py")).read()
_ns = {"__file__": os.path.join(SITE, "build.py")}
exec(compile(_src[:_src.index("\ncards = []")], "build.py", "exec"), _ns)
if PREVIA and os.path.exists(os.path.join(SITE, "previa_novos.py")):  # perfumes em teste, só na prévia
    _nv = open(os.path.join(SITE, "previa_novos.py")).read()
    exec(compile(_nv, "previa_novos.py", "exec"), _ns)
    _src += _nv
if os.path.exists(os.path.join(SITE, "amazon_novos.py")):  # perfumes com oferta só na Amazon
    _am = open(os.path.join(SITE, "amazon_novos.py")).read()
    exec(compile(_am, "amazon_novos.py", "exec"), _ns)
D = _ns
IMGFILE = dict(re.findall(r'"nome": "([^"]+)",.*?"img": open\(f"\{DIR\}/([a-z0-9_]+)_b64\.txt"\)', _src, re.S))
IMGFILE.update(_ns.get("IMGFILE_EXTRA", {}))
PRECOS = json.load(open(os.path.join(SITE, "precos.json")))
if V4:  # v4/links.json, esperando o ok: "troca" {link antigo: dados do novo}, "tira" [links fora da regra], "solto" [links em que o ML pode trocar o vendedor]
    _L4 = json.load(open(os.path.join(AQUI, "v4", "links.json")))
    SOLTOS = set(_L4["solto"])
    for _p in D["PERFUMES"]:
        _ls = _p["links"] if "links" in _p else [("", _p["link"])]
        _ns4 = []
        for _t, _u in _ls:
            if _u in _L4["tira"] and len(_ls) > 1:
                continue
            if _u in _L4["troca"]:
                _n = _L4["troca"][_u]
                PRECOS[_n["url"]] = {**{k: v for k, v in PRECOS.get(_u, {}).items() if k in ("nome", "tamanho")}, "status": "ok", **{k: v for k, v in _n.items() if k != "url"}}
                _u = _n["url"]
            _ns4.append((_t, _u))
        for _n in _L4["novo"].get(_p["nome"], []):  # tamanho novo
            PRECOS[_n["url"]] = {"status": "ok", "nome": _p["nome"], "tamanho": _n["tam"], **{k: v for k, v in _n.items() if k not in ("url", "tam")}}
            _ns4 = [(_t or re.sub(r".*· ", "", _p["tipo"]), _u) for _t, _u in _ns4] + [(_n["tam"], _n["url"])]
        if _ns4 != list(_ls):
            _p.pop("link", None)
            _p["links"] = _ns4
AMAZON = {k: v for k, v in json.load(open(os.path.join(SITE, "amazon.json"))).items() if not k.startswith("_")} if os.path.exists(os.path.join(SITE, "amazon.json")) else {}
HIST = json.load(open(os.path.join(SITE, "historico.json"))) if os.path.exists(os.path.join(SITE, "historico.json")) else []

FAMILIAS = [
    ("amadeirado", "Amadeirado", "Cedro, sândalo, vetiver e patchouli. Elegância seca e marcante."),
    ("citrico", "Cítrico", "Bergamota, limão e toranja. Frescor luminoso para o calor e o dia a dia."),
    ("aquatico", "Aquático", "Notas marinhas e sensação de brisa. Limpo, leve e versátil."),
    ("gourmand", "Gourmand", "Baunilha, caramelo, cacau e praliné. Doce, envolvente e marcante."),
    ("oriental", "Oriental", "Âmbar, incenso, benjoim e fava tonka. Quente, profundo e sensual."),
    ("aromatico", "Aromático", "Lavanda, sálvia e ervas. O frescor clássico, com personalidade."),
    ("floral", "Floral", "Jasmim, rosa, tuberosa e flor de laranjeira. Romântico e sofisticado."),
    ("especiado", "Especiado", "Canela, cardamomo, gengibre e pimenta. Calor e presença."),
]
FAM_NOME = {k: n for k, n, _ in FAMILIAS}
FAM_KW = {
    "amadeirado": ["cedro", "sândalo", "vetiver", "patchouli", "madeira", "guaiaco", "bétula", "musgo", "ébano"],
    "citrico": ["toranja", "bergamota", "limão", "laranja", "tangerina"],
    "aquatico": ["marinh"],
    "gourmand": ["baunilha", "caramelo", "praliné", "cacau", "castanha", "amêndoa", "tâmara", "toffee", "conhaque", "cachaça", "coco"],
    "oriental": ["âmbar", "incenso", "benjoim", "ameixa", "fava tonka"],
    "aromatico": ["lavanda", "sálvia", "menta", "louro"],
    "floral": ["flor de laranjeira", "rosa", "jasmim", "tuberosa", "orquídea", "íris", "floral"],
    "especiado": ["canela", "cardamomo", "gengibre", "pimenta", "cravo"],
}
# Família principal quando a contagem das notas não mostra o caráter do perfume
PRINCIPAL = {
    "Effervescent Summer": "citrico", "Effervescent": "citrico", "Y": "aromatico", "Libre": "floral",
    "Le Male Le Parfum": "oriental", "Fakhar Black": "aromatico", "1 Million": "especiado", "Hawas For Him": "aquatico",
    "Invictus": "aquatico", "Invictus Parfum": "aquatico", "Acqua di Giò Profondo": "aquatico",
    "Acqua di Giò Profondo EDT": "aquatico", "Phantom": "aromatico", "Le Beau": "amadeirado",
    "Floratta Red Passion": "floral", "Club de Nuit Intense Man": "amadeirado", "MYSLF": "floral",
    "Supremacy Collector's Edition": "amadeirado",
}
PRINCIPAL.update(_ns.get("PRINCIPAL_EXTRA", {}))


def familias(nome, notas):
    n = notas.lower()
    sc, pos = {}, {}
    for f, kws in FAM_KW.items():
        for k in kws:
            if k == "laranja":
                c = len(re.findall(r"(?<!flor de )laranja(?!ira)", n))
            elif k == "madeira":
                c = len(re.findall(r"madeira(?! de coco)", n))
            else:
                c = n.count(k)
            if c:
                sc[f] = sc.get(f, 0) + c
                pos[f] = max(pos.get(f, -1), n.find(k))
    fs = sorted(sc, key=lambda f: (-sc[f], -pos[f]))
    if nome in PRINCIPAL:
        p = PRINCIPAL[nome]
        fs = [p] + [f for f in fs if f != p]
    return fs


def tags_ocasiao(txt):
    t = txt.lower()
    oc = []
    if any(k in t for k in ("dia a dia", "trabalho", "dia e noite", "passeio")):
        oc.append("dia")
    if any(k in t for k in ("encontro", "noite", "balada")):
        oc.append("encontros")
    if any(k in t for k in ("festa", "evento", "balada")):
        oc.append("festas")
    if any(k in t for k in ("calor", "verão", "quente", "praia", "academia")):
        oc.append("calor")
    if "trabalho" in t:
        oc.append("trabalho")
    est = []
    if any(k in t for k in ("calor", "verão", "quente", "praia", "primavera", "academia")):
        est.append("verao")
    if "frio" in t:
        est.append("inverno")
    return oc, est


def intensidade(tipo):
    t = tipo.lower()
    if "toilette" in t or "deo" in t:
        return "leve"
    if any(k in t for k in ("intense", "extrait", "elixir", "concentr")) or re.match(r"^parfum", t):
        return "forte"
    return "media"


def slugify(s):
    s = unicodedata.normalize("NFD", s.replace("*", "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def brl(v):
    s = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + (s[:-3] if s.endswith(",00") else s)


def data_br(iso):
    return datetime.fromisoformat(iso).strftime("%d/%m/%Y")


SELO = {"oficial": "Loja oficial", "lider": "MercadoLíder"}
LOJA = {"ml": "Mercado Livre", "amazon": "Amazon"}
# selo de "Loja oficial" visto na página do anúncio em 30/12/2026
LOJAS_OFICIAIS = {"LAB 8", "B.Stories", "Bagatelle Perfumaria", "GRIFES & ESTILO", "Rabanne", "KLASSEY", "Azzaro", "BREUTRONIC", "O Boticário",
                  "JLD MAGAZINE", "WATHIQ PARFUMS", "Lipx", "Clube Rosa", "GLAM PERFUMES", "Época Cosméticos", "Rocha Importados",
                  "Flor de Primavera Cosméticos", "Kassio Perfumaria", "Auma Perfumaria", "TOP USA", "Natura", "Carolina Herrera",
                  "Jean Paul Gaultier", "Armani Beauty", "Lancôme", "Mugler", "Selvagem Essence", "Fran Makes", "KID'S LIFE",
                  "ALTIVEZ COSMÉTICOS", "Donzelas", "Mm Santos", "Barbours Beauty", "G-ECOMMERCE"}
LOJAS_LIDER = {"theonestore", "Oud Essence", "DCC PARFUM STORE", "ALQBEAUTY", "LOLABEAUTYSHOP", "VITORI"}
# vendas da loja vistas na página do anúncio em 30/12/2026 (só quem foi conferido); NF = selo "NF-e verificada"
LOJA_VENDAS = {"LAB 8": "10 mil", "B.Stories": "10 mil", "Bagatelle Perfumaria": "50 mil", "GRIFES & ESTILO": "10 mil", "Rabanne": "100 mil",
               "KLASSEY": "50 mil", "Azzaro": "1 milhão de", "BREUTRONIC": "10 mil", "Sieno": "750 mil", "BX TECH": "10 mil", "O Boticário": "750 mil",
               "JLD MAGAZINE": "10 mil", "WATHIQ PARFUMS": "100 mil", "Lipx": "100 mil", "Clube Rosa": "100 mil", "GLAM PERFUMES": "10 mil",
               "Época Cosméticos": "50 mil", "Rocha Importados": "50 mil", "DLXECOMMERCE": "10 mil", "Flor de Primavera Cosméticos": "10 mil",
               "Kassio Perfumaria": "10 mil", "Auma Perfumaria": "10 mil", "VITRINE DIGITAL SHOP": "10 mil", "RVIMPORTADORA": "10 mil",
               "Natura": "1 milhão de", "TOP USA": "5 mil", "Selvagem Essence": "100 mil", "Donzelas": "5 mil", "Jean Paul Gaultier": "100 mil",
               "G-ECOMMERCE": "10 mil", "luminestore": "10 mil", "DELLICATE": "10 mil", "Carolina Herrera": "100 mil"}
SEM_SELO_NF = {"O Boticário", "Época Cosméticos"}
if V4:  # vistos na página do anúncio em 31/12/2026
    LOJAS_OFICIAIS |= {"Zahir Parfums", "BELLE YANAWÁ"}
    LOJA_VENDAS.update({"AUMAPERFUMARIA": "100 mil", "HIGGORMENEZES": "50 mil", "KID'S LIFE": "50 mil", "Mugler": "1 milhão de", "Lancôme": "1 milhão de",
                        "Armani Beauty": "1 milhão de", "RAVISTORESP": "10 mil", "GLAMOURVARIEDADES": "10 mil", "VITORI": "10 mil", "ALTIVEZ COSMÉTICOS": "100 mil", "Zahir Parfums": "100", "BELLE YANAWÁ": "10 mil", "theonestore": "10 mil", "Oud Essence": "10 mil"})
TROCADOS = set(json.load(open(os.path.join(SITE, "links_trocados.json")))) if os.path.exists(os.path.join(SITE, "links_trocados.json")) else set()


def confianca(nome, ok):
    """Quadro de confiança: se o link foi trocado ou a loja citada não é mais a que vende, refaz com a loja atual."""
    base = D["CONFIANCA"].get(nome, [])
    ml = [o for o in ok if o["loja"] == "ml" and o.get("vendedor")]
    atuais = {o["vendedor"].lower() for o in ml}
    citadas = [re.split(r" · | \(| no Mercado", c)[0].replace("Loja oficial ", "").replace("MercadoLíder ", "").strip().lower()
               for c in base if c.startswith(("Loja oficial ", "MercadoLíder ")) and "Bidaya (KLASSEY)" not in c]
    trocou = any(o["url"].rsplit("/", 1)[-1] in TROCADOS for o in ml)
    if not ml or not (trocou or any(c and c != "mercadolíder" and c not in atuais for c in citadas)):
        return base
    vs = list(dict.fromkeys(o["vendedor"] for o in ml))
    out = [("Loja oficial " if v in LOJAS_OFICIAIS else "") + v + (f" · +{LOJA_VENDAS[v]} vendas" if v in LOJA_VENDAS else "") for v in vs[:3]]
    if all(v in LOJA_VENDAS and v not in SEM_SELO_NF for v in vs):
        out.append("NF-e verificada (nota fiscal)")
    return out

_ULT = datetime.fromisoformat(max(e.get("conferido", "2000-01-01T00:00") for e in PRECOS.values()))
PERF = []
FORA = []  # sem link funcionando agora: saem do catálogo, mas a página continua no ar
for ordem, p in enumerate(D["PERFUMES"]):
    nome = p["nome"]
    links = p["links"] if "links" in p else [("", p["link"])]
    vend_padrao = D["VENDEDOR"].get(nome)
    ofs = []
    for tam, url in links:
        e = PRECOS.get(url, {"status": "sem_dados"})
        o = {"tamanho": tam or re.sub(r".*· ", "", p["tipo"]) if "ml" in p["tipo"] else tam, "url": url, "status": e.get("status", "sem_dados"), "loja": "ml"}
        if not tam and "ml" not in p["tipo"]:
            o["tamanho"] = ""
        if o["status"] == "ok":
            o.update({k: e[k] for k in ("por", "de", "parcelas", "obs", "conferido") if k in e})
            o["condicional"] = bool(e.get("condicional"))
            o["pct"] = round(100 * (1 - e["por"] / e["de"])) if e.get("de") and not o["condicional"] else 0
            o["ref"] = e["de"] if o["condicional"] else e["por"]  # preço sem cupom
            v = e.get("vendedor")
            if v:
                selo = "oficial" if v in LOJAS_OFICIAIS else "lider" if v in LOJAS_LIDER else (vend_padrao[1] if vend_padrao and slugify(vend_padrao[0]) == slugify(v) else "")
                o["vendedor"], o["selo"] = v, selo
            elif vend_padrao and len(links) == 1 and not e.get("sem_vendedor"):  # loja anotada para o único link do perfume
                o["vendedor"], o["selo"] = vend_padrao
        ofs.append(o)
    amz = [{"tamanho": a.get("tamanho", ""), "url": a["url"], "loja": "amazon", "vendedor": "Amazon.com.br"} for a in AMAZON.get(nome, [])] if AMZ_BOTAO else []
    for a in [] if AMZ_BOTAO else AMAZON.get(nome, []):  # ofertas da Amazon (preço conferido à mão)
        pa = round(100 * (1 - a["por"] / a["de"])) if a.get("de") else 0
        ofs.append({"tamanho": a.get("tamanho", ""), "url": a["url"], "status": "ok", "loja": "amazon", "por": a["por"],
                    "de": a.get("de") or a["por"], "conferido": a["conferido"], "condicional": False, "pct": pa, "ref": a["por"],
                    "vendedor": a.get("vendedor", "Amazon.com.br"), "selo": "", "parcelas": a.get("parcelas", ""), "obs": a.get("obs", "")})
    ok = [o for o in ofs if o["status"] == "ok"]
    # preço visto há mais de 5 dias (Amazon, conferida à mão) aparece com a data, mas não disputa "mais barato" nem vira o preço principal
    novos = [o for o in ok if (_ULT - datetime.fromisoformat(o["conferido"])).days <= 5] or ok
    for o in ok:  # mesmo tamanho nas duas lojas: marca a mais barata
        rivais = [q for q in novos if q["loja"] != o["loja"] and q["tamanho"] == o["tamanho"]] if o in novos else []
        o["mais_barato"] = bool(rivais) and all(o["ref"] < q["ref"] for q in rivais)
    if not ok:  # anúncio pausado ou link quebrado: sai do catálogo e a página avisa que está indisponível
        insp_ = D["INSPIRADO"].get(nome) or D["LEMBRA"].get(nome)
        FORA.append({"nome": nome, "slug": slugify(nome), "marca": p["marca"], "tipo": p["tipo"], "frase": p["frase"], "notas": p["notas"],
                     "ocasiao": p["ocasiao"], "genero": p.get("genero") or D["GENERO"][nome], "insp": insp_, "familias": familias(nome, p["notas"]),
                     "img_b64": IMGFILE.get(nome), "img_url": D.get("IMGURL", {}).get(nome), "ofertas": ofs, "ordem": ordem})
        continue
    melhor = max(novos, key=lambda o: (o["pct"] >= OFERTA_MIN, o["pct"], -o["ref"]))
    if melhor["pct"] < OFERTA_MIN:
        melhor = min(novos, key=lambda o: o["ref"])
    g = p.get("genero") or D["GENERO"][nome]
    oc, est = tags_ocasiao(p["ocasiao"])
    insp = D["INSPIRADO"].get(nome) or D["LEMBRA"].get(nome)
    cats = []
    if nome in D["DESIGNERS"]:
        cats.append("importados")
    if nome in D["ARABES"]:
        cats.append("arabes")
    if nome in D["NACIONAIS"]:
        cats.append("nacionais")
    if nome in D["INSPIRADO"]:
        cats.append("nicho")
    pct = max(o["pct"] for o in novos)
    if pct >= OFERTA_MIN:
        cats.append("ofertas")
    if V4 and amz:
        cats.append("amazon")
    PERF.append({
        "nome": nome, "slug": slugify(nome), "marca": p["marca"], "tipo": p["tipo"], "frase": p["frase"],
        "notas": p["notas"], "ocasiao": p["ocasiao"], "genero": g, "ofertas": ofs, "ok": ok, "melhor": melhor, "amz": amz,
        "preco": min(o["ref"] for o in novos), "pct": pct, "familias": familias(nome, p["notas"]),
        "ocasioes": oc, "estacoes": est, "intensidade": intensidade(p["tipo"]), "insp": insp,
        "nicho": nome in D["INSPIRADO"], "cats": cats, "ordem": ordem, "img_b64": IMGFILE.get(nome),
        "img_url": D.get("IMGURL", {}).get(nome),
        "confianca": confianca(nome, ok),
        "conferido": max(o.get("conferido", "") for o in ok),
    })
BY = {p["slug"]: p for p in PERF}
# data da última conferência geral (a mais comum): conferir só alguns links não muda a data do site todo
ULTIMA = __import__("collections").Counter(e.get("conferido", "2000-01-01T00:00") for e in PRECOS.values()).most_common(1)[0][0]


def velho(o):
    """Preço conferido há mais de 5 dias em relação à última conferência (hoje, os da Amazon, vistos à mão)."""
    return (datetime.fromisoformat(ULTIMA) - datetime.fromisoformat(o["conferido"])).days > 5


GEN_ROT = {"masculino": "Masculino", "feminino": "Feminino", "compartilhavel": "Compartilhável"}
INT_ROT = {"leve": "Leve", "media": "Equilibrada", "forte": "Marcante"}
EST_ROT = {"verao": "Calor", "inverno": "Frio"}


def url(path=""):
    return BASE + path.lstrip("/")


def foto(p, ext="webp", absoluto=False):
    """Endereço da foto do perfume: cópia local ou, se houver, a foto do Mercado Livre."""
    if p.get("img_url"):
        return p["img_url"] if ext == "webp" else re.sub(r"\.webp$", ".jpg", p["img_url"])
    if V4 and dentro.frasco(p["slug"]):
        v = hashlib.md5(open(dentro.frasco(p["slug"]), "rb").read()).hexdigest()[:8]
        return (DOMINIO + "/" if absoluto else BASE) + "assets/img/" + p["slug"] + "." + ext + "?v=" + v
    v = hashlib.md5(open(os.path.join(SITE, p["img_b64"] + "_b64.txt"), "rb").read()).hexdigest()[:8] if p.get("img_b64") else ""
    return (DOMINIO + "/" if absoluto else BASE) + "assets/img/" + p["slug"] + "." + ext + (f"?v={v}" if v else "")


# ---------------------------------------------------------------- histórico de preços (só conferências reais)
_SER = {}
for _h in HIST:
    if _h.get("status") == "ok" and _h.get("por"):
        # com cupom, vale o preço sem cupom (o mesmo critério do resto do site)
        _SER.setdefault(_h["url"], {})[_h["data"]] = _h["de"] if _h.get("cond") and _h.get("de") else _h["por"]


def serie(o):
    """[(data, preço)] de cada conferência do link, da mais antiga para a mais nova."""
    d = dict(_SER.get(o["url"], {}))
    if o.get("conferido") and o.get("ref"):
        d[o["conferido"][:10]] = o["ref"]
    return sorted(d.items())


def menor_registrado(o):
    """True quando o preço atual é o menor já registrado e já custou mais (mínimo de 4 conferências)."""
    s = [v for _, v in serie(o)]
    return len(s) >= 4 and s[-1] <= min(s) and max(s) > s[-1] * 1.02


def dm(iso):
    return f"{iso[8:10]}/{iso[5:7]}"


def grafico(o, rotulo=""):
    pts = serie(o)
    if not pts:
        return ""
    vs = [v for _, v in pts]
    lo, hi, atual = min(vs), max(vs), vs[-1]
    if len(pts) == 1:
        return f'''<div class="chart one"><div class="chart-y"><span>{brl(atual)}</span></div><div class="chart-area"><i class="dot now" style="left:100%;top:50%"></i></div><div class="chart-x"><span>{dm(pts[0][0])}</span></div></div>
<p class="note-small">Um registro disponível. O histórico cresce a cada nova conferência.</p>'''
    t0 = datetime.fromisoformat(pts[0][0]).toordinal()
    tn = datetime.fromisoformat(pts[-1][0]).toordinal()
    X = lambda d: 100 * (datetime.fromisoformat(d).toordinal() - t0) / max(1, tn - t0)
    Y = lambda v: 50 if hi == lo else 12 + 76 * (hi - v) / (hi - lo)
    path = f"M{X(pts[0][0]):.1f},{Y(vs[0]):.1f}"
    for d, v in pts[1:]:  # em degraus: entre duas conferências vale o último preço visto
        path += f"H{X(d):.1f}V{Y(v):.1f}"
    dots = "".join(f'<i class="dot{" now" if k == len(pts) - 1 else ""}" style="left:{X(d):.1f}%;top:{Y(v):.1f}%" title="{data_br(d)}: {brl(v)}"></i>' for k, (d, v) in enumerate(pts))
    ys = f'<span style="top:{Y(hi):.0f}%">{brl(hi)}</span>' + (f'<span style="top:{Y(lo):.0f}%">{brl(lo)}</span>' if hi != lo else "")
    linhas = "".join(f"<tr><td>{data_br(d)}</td><td>{brl(v)}</td></tr>" for d, v in reversed(pts))
    return f'''<div class="chart" role="img" aria-label="Preço{" do frasco de " + E(rotulo) if rotulo else ""} em {len(pts)} conferências: menor {brl(lo)}, maior {brl(hi)}, atual {brl(atual)}">
 <div class="chart-y">{ys}</div>
 <div class="chart-area"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{path}V100H0Z" class="fill"/><path d="{path}" class="line"/></svg>{dots}</div>
 <div class="chart-x"><span>{dm(pts[0][0])}</span><span>{dm(pts[-1][0])}</span></div>
</div>
<dl class="chart-stats"><div><dt>Atual</dt><dd>{brl(atual)}</dd></div><div><dt>Menor</dt><dd>{brl(lo)}</dd></div><div><dt>Maior</dt><dd>{brl(hi)}</dd></div></dl>
<details class="chart-table"><summary>Ver as {len(pts)} conferências</summary><table><thead><tr><th scope="col">Data</th><th scope="col">Preço</th></tr></thead><tbody>{linhas}</tbody></table></details>'''


# ---------------------------------------------------------------- arquivos estáticos
ASSETS = os.path.join(OUT, "assets")


def preparar_assets():
    if os.path.isdir(ASSETS):
        shutil.rmtree(ASSETS)
    os.makedirs(os.path.join(ASSETS, "img"))
    for f in sorted(os.listdir(os.path.join(AQUI, "static"))):
        a = os.path.join(AQUI, "static", f)
        shutil.copytree(a, os.path.join(ASSETS, f)) if os.path.isdir(a) else shutil.copy(a, os.path.join(ASSETS, f))
    if V4:
        shutil.copytree(os.path.join(dentro.V4, "ing"), os.path.join(ASSETS, "ing"))
        shutil.copy(os.path.join(dentro.V4, "dentro.js"), os.path.join(ASSETS, "dentro.js"))
        open(os.path.join(ASSETS, "site.css"), "w").write(css_final())
        js = open(os.path.join(ASSETS, "site.js")).read()
        assert js.count("  /* Clube VIP: cliques") == 1
        open(os.path.join(ASSETS, "site.js"), "w").write(js.replace("  /* Clube VIP: cliques", "  window.cbEvento = evento;\n  /* Clube VIP: cliques"))
    for p in PERF + FORA:
        if V4 and dentro.frasco(p["slug"]):  # frasco nítido (600x720) com fundo transparente; nos cards vai no creme do site
            f = Image.open(dentro.frasco(p["slug"])).convert("RGBA")
            im = Image.new("RGB", f.size, "#F3ECE2")
            im.paste(f, (0, 0), f)
            im.save(os.path.join(ASSETS, "img", p["slug"] + ".webp"), quality=84, method=6)
            im.save(os.path.join(ASSETS, "img", p["slug"] + ".jpg"), quality=86)
            shutil.copy(dentro.frasco(p["slug"]), os.path.join(ASSETS, "img", p["slug"] + "-f.webp"))
            continue
        if p["img_url"]:  # foto direto do Mercado Livre (sem cópia local)
            continue
        raw = open(os.path.join(SITE, p["img_b64"] + "_b64.txt")).read().split(",")[-1]
        im = Image.open(io.BytesIO(base64.b64decode(raw))).convert("RGB")
        im.save(os.path.join(ASSETS, "img", p["slug"] + ".webp"), quality=84, method=6)
        im.save(os.path.join(ASSETS, "img", p["slug"] + ".jpg"), quality=86)  # para redes sociais (Open Graph)
    open(os.path.join(ASSETS, "favicon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2A1A12"/>'
        '<text x="32" y="41" text-anchor="middle" font-family="Georgia,serif" font-size="25" fill="#C6A15B">C&amp;B</text></svg>')
    og_imagem()


def og_imagem():
    W, H = 1200, 630
    img = Image.open(os.path.join(AQUI, "static", "hero-1200.webp")).convert("RGB")
    img = img.crop((0, img.height - H - 20, W, img.height - 20))
    d = ImageDraw.Draw(img)
    FD = "/usr/share/fonts"
    lora = f"{FD}/truetype/google-fonts/Lora-Variable.ttf"
    lora_i = f"{FD}/truetype/google-fonts/Lora-Italic-Variable.ttf"
    inter = f"{FD}/opentype/inter/Inter-SemiBold.otf"
    gold, light, mut = (198, 161, 91), (245, 241, 232), (183, 167, 143)
    d.text((80, 96), "C&B PARFUMS", font=ImageFont.truetype(inter, 22), fill=gold, spacing=0)
    d.text((80, 170), "Grandes fragrâncias.", font=ImageFont.truetype(lora, 58), fill=light)
    d.text((80, 252), "Escolhas inteligentes.", font=ImageFont.truetype(lora_i, 58), fill=gold)
    d.text((80, 372), "Perfumes originais com preço\nconferido e a loja que vende.", font=ImageFont.truetype(inter, 28), fill=mut, spacing=12)
    d.text((80, 520), "cbparfumss.com.br", font=ImageFont.truetype(inter, 24), fill=gold)
    img.save(os.path.join(ASSETS, "og.jpg"), quality=86)


def css_final():
    return dentro.css(open(os.path.join(AQUI, "static", "site.css")).read())


def ver(f):
    if V4 and f == "site.css":
        return hashlib.md5(css_final().encode()).hexdigest()[:8]
    if V4 and f == "site.js":
        return hashlib.md5(open(os.path.join(AQUI, "static", f), "rb").read() + b"4").hexdigest()[:8]
    return hashlib.md5(open(os.path.join(AQUI, "static", f), "rb").read()).hexdigest()[:8]


# ---------------------------------------------------------------- pedaços de página
IC = {
    "scale": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 4v16M7 20h10M5 6.5h14M5 6.5 2.5 13a2.7 2.7 0 0 0 5 0zM19 6.5 16.5 13a2.7 2.7 0 0 0 5 0z"/></svg>',
    "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M20 12.5 12.5 20a1.8 1.8 0 0 1-2.5 0L4 14V4h10l6 6a1.8 1.8 0 0 1 0 2.500z"/><circle cx="8.700" cy="8.700" r="1.300"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg>',
    "tt": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 3c.3 2.2 1.6 3.6 3.9 3.8v3.1c-1.4.1-2.7-.3-3.9-1.1v5.9c0 3.6-2.6 6.3-6.2 6.3A6.2 6.2 0 0 1 4.2 15c0-3.7 3.1-6.4 6.9-6v3.2c-1.9-.3-3.6.9-3.6 2.8 0 1.7 1.3 3 3 3 1.8 0 3-1.3 3-3.3V3h3.1z"/></svg>',
    "wpp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.2-.1-1-.4-1.9-1.2-.7-.6-1.2-1.4-1.3-1.6-.1-.2 0-.4.1-.5l.4-.4.3-.5v-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9.6.3 1.1.4 1.5.5.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 12.5 4.2 4L19 7"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
    "share": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="m8.2 10.8 7.6-3.6M8.2 13.2l7.6 3.6"/></svg>',
    "out": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
}

CATEGORIAS = [
    # slug, rótulo curto, título h1, título <title>, descrição, filtro
    ("perfumes-masculinos", "Masculinos", "Perfumes masculinos", "Perfumes masculinos originais com desconto",
     "Dos frescos para o trabalho aos ambarados para a noite: perfumes masculinos originais, com o preço conferido no Mercado Livre e a loja que vende cada um.",
     lambda p: p["genero"] == "masculino"),  # unissex ficam só em Compartilháveis (Caio 04/12)
    ("perfumes-femininos", "Femininos", "Perfumes femininos", "Perfumes femininos originais com desconto",
     "Florais, gourmands e orientais femininos, de Good Girl a Libre, com preço conferido e loja identificada.",
     lambda p: p["genero"] == "feminino"),
    ("perfumes-arabes", "Árabes", "Perfumes árabes", "Perfumes árabes originais: Lattafa, Armaf, Bidaya e mais",
     "Perfumes das casas árabes, conhecidos pela intensidade e pelo preço acessível. Indicamos quando um deles lembra uma fragrância de nicho.",
     lambda p: "arabes" in p["cats"]),
    ("perfumes-importados", "Importados", "Perfumes importados de grife", "Perfumes importados de grife com desconto",
     "Jean Paul Gaultier, Rabanne, Armani, Azzaro, Carolina Herrera e Yves Saint Laurent, vendidos por lojas oficiais e lojas bem avaliadas.",
     lambda p: "importados" in p["cats"]),
    ("perfumes-inspirados-em-nicho", "Inspirados em nicho", "Perfumes inspirados em fragrâncias de nicho", "Perfumes inspirados em fragrâncias de nicho e luxo",
     "Perfumes com identidade própria que lembram fragrâncias de nicho, como Aventus, Althaïr e Angels’ Share, por uma fração do preço. Em cada um, dizemos qual perfume ele lembra.",
     lambda p: p["nicho"]),
    ("perfumes-nacionais", "Nacionais", "Perfumes nacionais", "Perfumes nacionais: Boticário, Granado e Lab 8",
     "Perfumaria brasileira de qualidade, com preço justo.",
     lambda p: "nacionais" in p["cats"]),
]
SELECOES = [
    ("para-trabalhar", "Para trabalhar", "Perfumes para trabalhar", "Agradáveis de perto e na medida certa para ambientes fechados.",
     lambda p: "trabalho" in p["ocasioes"]),
    ("para-encontros", "Para encontros", "Perfumes para encontros", "Fragrâncias envolventes para a noite e para chamar atenção de perto.",
     lambda p: "encontros" in p["ocasioes"]),
    ("festas-e-ocasioes-especiais", "Festas e ocasiões especiais", "Perfumes para festas e ocasiões especiais", "Presença e personalidade para eventos, festas e baladas.",
     lambda p: "festas" in p["ocasioes"]),
    ("perfumes-para-o-verao", "Para o verão", "Perfumes para o verão", "Cítricos, aquáticos e frescos que funcionam no calor.",
     lambda p: "verao" in p["estacoes"]),
    ("perfumes-para-o-inverno", "Para o inverno", "Perfumes para o inverno", "Quentes, doces e ambarados, feitos para dias frios.",
     lambda p: "inverno" in p["estacoes"]),
    ("custo-beneficio", "Custo-benefício", "Perfumes com ótimo custo-benefício", "Até R$ 300 pelo último preço conferido. Muitos lembram fragrâncias bem mais caras.",
     lambda p: p["preco"] <= 300),
]

ORCAMENTOS = [
    (200, "perfumes-ate-200", "Perfumes até R$ 200", "Perfumes originais até R$ 200 pelo último preço conferido: ótimos para presentear ou para começar a coleção."),
    (300, "perfumes-ate-300", "Perfumes até R$ 300", "Perfumes originais até R$ 300 pelo último preço conferido. Muitos árabes que lembram fragrâncias bem mais caras."),
    (500, "perfumes-ate-500", "Perfumes até R$ 500", "Perfumes originais até R$ 500 pelo último preço conferido, incluindo importados de grife em promoção."),
]
# Pares de comparação (só entram se os dois estiverem no site)
PARES = [
    ("fakhar-black", "y"), ("club-de-nuit-intense-man", "supremacy-collector-s-edition"), ("liquid-brun", "habibi-king"),
    ("khamrah", "sx-on-the-rocks"), ("le-male-le-parfum", "le-male-elixir"), ("stronger-with-you", "stronger-with-you-powerfully"),
    ("invictus", "invictus-parfum"), ("invictus-parfum", "invictus-victory-absolu"), ("acqua-di-gio-profondo-edt", "acqua-di-gio-profondo"),
    ("good-girl", "good-girl-jasmine-absolute"), ("1-million", "1-million-black"), ("effervescent", "effervescent-summer"),
    ("wanted", "the-most-wanted"), ("le-beau", "le-beau-le-parfum"), ("maktub-gold", "maktub-la-vie"), ("asad-bourbon", "liquid-brun"),
    ("y", "myslf"), ("le-male-le-parfum", "stronger-with-you"), ("club-de-nuit-intense-man", "glitch"),
]


def head(title, desc, path, img=None, ld=None, noindex=False, extra=""):
    canon = DOMINIO + "/" + path.lstrip("/")
    if V4:
        title, desc = dentro.titulo(title), dentro.descricao(desc)
    img = img or DOMINIO + "/assets/og.jpg"
    robots = '<meta name="robots" content="noindex,follow">' if (noindex or PREVIA) else '<meta name="robots" content="index,follow,max-image-preview:large">'
    ga = f'<script>window.CB_BASE="{BASE}";' + (f'window.CB_GA="{GA_ID}";' if GA_ID and not PREVIA else '') + '</script>'  # carregado só após consentimento (site.js)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#FBF9F5">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="C&amp;B Parfums">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{url('assets/favicon.svg')}" type="image/svg+xml">
<link rel="preload" href="{url('assets/fonts/cg-500.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{url('assets/fonts/inter.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{url('assets/site.css')}?v={ver('site.css')}">
{extra}{ga}{lds}
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
{'<div class="preview-bar">Prévia do novo site. O site oficial continua no ar até a aprovação.</div>' if PREVIA else ''}"""


def faixa_lojas(ativo):
    """Celular: as duas lojas sempre à vista, logo abaixo do menu."""
    if not V4:
        return ""
    cur = ' aria-current="page"'
    return f"""
<nav class="lojas-top" aria-label="Escolha a loja"><a href="{url('perfumes/')}"{cur if ativo == 'perfumes' else ''}>Mercado Livre</a><a href="{url('amazon/')}"{cur if ativo == 'amazon' else ''}>Amazon</a></nav>"""


def topo(ativo=""):
    def a(path, txt, k):
        cur = ' aria-current="page"' if k == ativo else ""
        return f'<a href="{url(path)}"{cur}>{txt}</a>'
    subs = "".join(f'<a href="{url(c[0] + "/")}">{c[1]}</a>' for c in CATEGORIAS) + "".join(f'<a href="{url(o[1] + "/")}">{o[2]}</a>' for o in ORCAMENTOS) + f'<a href="{url("comparar/")}">Comparações</a>'

    drawer_subs = "".join(f'<li class="sub"><a href="{url(c[0] + "/")}">{c[1]}</a></li>' for c in CATEGORIAS)
    return f"""<header class="top">
 <div class="wrap top-in">
  <a class="logo" href="{url()}" aria-label="C&amp;B Parfums, página inicial"><b>C<i>&amp;</i>B</b><span>PARFUMS</span></a>
  <nav class="nav" aria-label="Principal">
   {a('ofertas/', 'Ofertas', 'ofertas')}{a('amazon/', 'Na Amazon', 'amazon') if V4 else ''}
   <div class="has-sub">{a('perfumes/', 'Perfumes', 'perfumes')}<div class="subnav">{subs}</div></div>
   {a('descubra/', 'Descubra seu perfume', 'descubra')}
   {a('sobre/', 'Sobre', 'sobre')}
  </nav>
  <a class="zap-top" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="topo">{IC['wpp']} Ofertas no WhatsApp</a>
  <button class="icon-btn" id="search-btn" type="button" aria-label="Buscar perfume" aria-controls="search-bar" aria-expanded="false">{IC['search']}</button>
  <a class="icon-btn has-n" href="{url('favoritos/')}" aria-label="Favoritos e preços desejados">{IC['heart']}<b class="n" data-n="fav">0</b></a>
  <a class="icon-btn has-n" href="{url('comparar/')}" data-ir-comparar aria-label="Comparar perfumes">{IC['scale']}<b class="n" data-n="cmp">0</b></a>
  <button class="icon-btn menu-btn" id="menu-btn" type="button" aria-label="Abrir menu" aria-controls="drawer" aria-expanded="false">{IC['menu']}</button>
 </div>
 <div class="search-bar" id="search-bar" data-panel hidden>
  <form class="wrap search-form" action="{url('perfumes/')}" role="search">
   <label class="sr-only" for="busca-topo">Buscar perfume, marca ou nota</label>
   <input id="busca-topo" name="q" type="search" placeholder="Perfume, marca ou nota (ex.: baunilha)" autocomplete="off">
   <button class="btn btn-gold" type="submit">Buscar</button>
  </form>
 </div>
 <nav class="drawer wrap" id="drawer" data-panel hidden aria-label="Menu">
  <ul>
   <li><a class="d-quiz" href="{url('descubra/')}">Descubra seu perfume ideal <span aria-hidden="true">→</span></a></li>
   <li><a href="{url('ofertas/')}">Ofertas <span aria-hidden="true">→</span></a></li>{f'<li><a href="{url("amazon/")}">Perfumes na Amazon <span aria-hidden="true">→</span></a></li>' if AMZ_PAG else ''}
   <li><a href="{url('perfumes/')}">Todos os perfumes <span aria-hidden="true">→</span></a></li>
   {drawer_subs}
   <li><a href="{url('favoritos/')}">Favoritos e preços desejados <span aria-hidden="true">→</span></a></li>
   <li><a href="{url('comparar/')}">Comparar perfumes <span aria-hidden="true">→</span></a></li>
   <li><a href="{url('sobre/')}">Sobre a C&amp;B <span aria-hidden="true">→</span></a></li>
  </ul>
  <div class="social">
   <a class="btn btn-line" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="menu">{IC['wpp']} Ofertas no WhatsApp</a>
   <a class="icon-btn" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{IC['ig']}</a>
   <a class="icon-btn" href="{TIKTOK}" target="_blank" rel="noopener" aria-label="TikTok">{IC['tt']}</a>
  </div>
 </nav>
</header>{faixa_lojas(ativo)}
<main id="conteudo">"""


def rodape(scripts=""):
    cats = "".join(f'<li><a href="{url(c[0] + "/")}">{c[2]}</a></li>' for c in CATEGORIAS[:6])
    sels = "".join(f'<li><a href="{url("selecao/" + s[0] + "/")}">{s[2]}</a></li>' for s in SELECOES[:5])
    return f"""</main>
<footer class="foot">
 <div class="wrap">
  <div class="foot-grid">
   <div>
    <a class="logo" href="{url()}"><b>C<i>&amp;</i>B</b><span>PARFUMS</span></a>
    <p>Curadoria de perfumaria: selecionamos perfumes originais, conferimos os preços e mostramos quem vende cada um.</p>
    <div class="social">
     <a class="icon-btn" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{IC['ig']}</a>
     <a class="icon-btn" href="{TIKTOK}" target="_blank" rel="noopener" aria-label="TikTok">{IC['tt']}</a>
     <a class="icon-btn" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="rodape" aria-label="{ZAP.capitalize()} de ofertas no WhatsApp">{IC['wpp']}</a>
    </div>
   </div>
   <div><h3>Explorar</h3><ul><li><a href="{url('ofertas/')}">Ofertas</a></li>{cats}{f'<li><a href="{url("amazon/")}">Perfumes na Amazon</a></li>' if AMZ_PAG else ''}</ul></div>
   <div><h3>Seleções</h3><ul>{sels}<li><a href="{url('descubra/')}">Descubra seu perfume ideal</a></li><li><a href="{url('favoritos/')}">Favoritos e preços desejados</a></li><li><a href="{url('comparar/')}">Comparar perfumes</a></li></ul></div>
   <div><h3>A C&amp;B</h3><ul>
    <li><a href="{url('sobre/')}">Sobre e metodologia</a></li>
    <li><a href="{url('sobre/')}#transparencia">Transparência sobre links</a></li>
    <li><a href="{url('privacidade/')}">Política de privacidade</a></li>
    <li><a href="{url('termos/')}">Termos de uso</a></li>
    <li><a href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="rodape">{ZAP.capitalize()} de ofertas no WhatsApp</a></li>
    <li><button class="linkish" type="button" data-cookies>Preferências de cookies</button></li>
   </ul></div>
  </div>
  <div class="foot-legal">
   <p>A C&amp;B Parfums não vende produtos. Indicamos ofertas de lojas do Mercado Livre e da Amazon: a venda, o pagamento, a entrega e o atendimento são feitos pela loja. Quando você compra por um dos nossos links, podemos receber uma comissão, sem custo extra para você.</p>
   <p>Última conferência de preços: {data_br(ULTIMA)}. Preços e estoque podem mudar a qualquer momento; o valor que vale é o da loja.</p>
   <p>© {datetime.now().year} C&amp;B Parfums · @cbparfumss</p>
  </div>
 </div>
</footer>
<div class="cmp-tray" id="cmp-tray" role="region" aria-label="Perfumes para comparar" hidden>
 <p><b data-cmp-n></b><span data-cmp-nomes></span></p>
 <a class="btn btn-gold" href="{url('comparar/')}" data-ir-comparar>Comparar</a>
 <button type="button" data-cmp-limpar aria-label="Limpar comparação">×</button>
</div>
<a class="wpp-fab" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="botao_flutuante" aria-label="Entrar no {ZAP} de ofertas no WhatsApp">{IC['wpp']}<span>Ofertas no WhatsApp</span></a>
<script src="{url('assets/site.js')}?v={ver('site.js')}" defer></script>
{scripts}
</body>
</html>
"""


def link_oferta(p, o, cls, txt, origem, pos=""):
    return (f'<a class="{cls}" href="{E(o["url"])}" target="_blank" rel="sponsored noopener" data-oferta '
            f'data-perfume="{E(p["nome"])}" data-marca="{E(p["marca"])}" data-tamanho="{E(o.get("tamanho", ""))}" data-loja="{E(o.get("vendedor", ""))}" '
            f'data-preco="{o.get("ref", 0)}" data-desconto="{o.get("pct", 0)}" data-site="{o.get("loja", "ml")}" data-origem="{origem}"{f' data-pos="{pos}"' if pos != "" else ""}>{txt}</a>')


def preco_html(o, cls="card-price"):
    s = ""
    if o.get("condicional"):
        s = f'<strong>{brl(o["de"])}</strong><span class="pc">{brl(o["por"])} com cupom</span>'
    else:
        if o.get("pct", 0) >= 5:
            s += f'<s aria-label="Preço anterior">{brl(o["de"])}</s>'
        s += f'<strong>{brl(o["por"])}</strong>'
    return s


def card(p, origem, i=99, rico=False):
    o = p["melhor"]
    badge = f'<span class="badge">-{o["pct"]}%</span>' if o["pct"] >= OFERTA_MIN else ""
    insp = f'<p class="card-insp">{E(p["insp"][0])} {E(p["insp"][1])}</p>' if p["insp"] else ""
    baixo = '<p class="low">Menor preço que já registramos</p>' if menor_registrado(o) else ""
    outras = [q for q in p["ok"] if q["loja"] != o["loja"]]
    onde = {"oficial": "Loja oficial · Mercado Livre", "lider": "MercadoLíder"}.get(o.get("selo"), LOJA[o["loja"]])
    loja = f'<p class="card-store">{onde}</p>'
    if outras:
        q = min(outras, key=lambda q: q["ref"])
        loja = f'<p class="card-store">{onde} · {link_oferta(p, q, "alt-link", LOJA[q["loja"]] + " " + brl(q["ref"]), origem + "_alt", i)}</p>'
    elif p["amz"] and not V4:
        q = next((a for a in p["amz"] if a["tamanho"] == o["tamanho"]), p["amz"][0])
        loja = f'<p class="card-store">{onde} · {link_oferta(p, q, "alt-link", "ver na Amazon", origem + "_alt", i)}</p>'
    tam = '<span class="size">Vários tamanhos</span>' if len({q["tamanho"] for q in p["ok"] + p["amz"]}) > 1 else ""  # sem ml no card: o cliente achava que só tinha aquele tamanho
    data = f'<span class="price-date">Conferido em {data_br(o["conferido"])[:5]}</span>' if rico or velho(o) else ""
    busca = " ".join([p["nome"], p["marca"], p["notas"], " ".join(FAM_NOME[f] for f in p["familias"]), (p["insp"][1] if p["insp"] else "")])
    lazy = 'loading="lazy" decoding="async"' if i > 3 else 'fetchpriority="high"' if i == 0 else ""
    bt_amz = ""
    if V4 and p["amz"]:
        q = next((a for a in p["amz"] if a["tamanho"] == o["tamanho"]), p["amz"][0])
        bt_amz = link_oferta(p, q, "btn btn-amz", "Ver na Amazon", origem + "_amazon", i)
    return f"""<article class="card" data-slug="{p['slug']}" data-nome="{E(p['nome'].lower())}" data-genero="{p['genero']}" data-cats="{' '.join(p['cats'])}" data-familias="{' '.join(p['familias'])}" data-marca="{slugify(p['marca'])}" data-ocasioes="{' '.join(p['ocasioes'])}" data-preco="{p['preco']}" data-pct="{p['pct']}" data-ordem="{p['ordem']}" data-busca="{E(busca)}" data-conferido="{o.get('conferido', '')}">
 <a class="card-img" href="{url('perfume/' + p['slug'] + '/')}" tabindex="-1" aria-hidden="true"><img src="{foto(p)}" alt="" width="300" height="360" {lazy}></a>
 {badge}
 <div class="card-act">
  <button class="fav" type="button" data-slug="{p['slug']}" aria-pressed="false" aria-label="Salvar {E(p['nome'])} nos favoritos">{IC['heart']}</button>
  <button class="cmp" type="button" data-slug="{p['slug']}" data-nome="{E(p['nome'])}" aria-pressed="false" aria-label="Comparar {E(p['nome'])}">{IC['scale']}</button>
 </div>
 <div class="card-body">
  <p class="card-brand">{E(p['marca'])}</p>
  <h3 class="card-name"><a href="{url('perfume/' + p['slug'] + '/')}">{E(p['nome'])}</a></h3>
  {insp}
  <p class="card-price">{preco_html(o)}{tam}{data}</p>
  {baixo}{loja}
  {link_oferta(p, o, 'btn btn-card', 'Ver oferta', origem, i)}{bt_amz}
 </div>
</article>"""


def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(content)


def crumbs(*items):
    out = [f'<a href="{url()}">Início</a>']
    for href, txt in items:
        out.append(f'<a href="{url(href)}">{E(txt)}</a>' if href else E(txt))
    return '<nav class="crumbs" aria-label="Você está em">' + " / ".join(out) + "</nav>"


def ld_crumbs(*items):
    el = [{"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"}]
    for i, (href, txt) in enumerate(items, 2):
        el.append({"@type": "ListItem", "position": i, "name": txt, "item": DOMINIO + "/" + href})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}


def ld_lista(lista, nome):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": nome,
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{DOMINIO}/perfume/{p['slug']}/", "name": p["nome"]}
                                for i, p in enumerate(lista)]}


# ---------------------------------------------------------------- páginas
def catalogo(lista, origem, filtros=True, ordem="destaque", mostrar_genero=True):
    chips = ""
    if filtros:
        g = "".join(f'<button class="chip" type="button" data-f="genero" data-v="{k}" aria-pressed="false">{v}</button>'
                    for k, v in [("todos", "Todos"), ("masculino", "Masculinos"), ("feminino", "Femininos")]) if mostrar_genero else ""
        c = "".join(f'<button class="chip" type="button" data-f="cat" data-v="{k}" aria-pressed="false">{v}</button>'
                    for k, v in [("ofertas", "Com desconto"), ("arabes", "Árabes"), ("importados", "Importados"), ("nicho", "Inspirados em nicho"), ("nacionais", "Nacionais")])
        if V4 and any("amazon" in p["cats"] for p in lista):
            c = '<button class="chip chip-amz" type="button" data-f="cat" data-v="amazon" aria-pressed="false">Na Amazon</button>' + c
        fams = "".join(f'<option value="{k}">{n}</option>' for k, n, _ in FAMILIAS if any(k in p["familias"] for p in lista))
        marcas = "".join(f'<option value="{slugify(m)}">{E(m)}</option>' for m in sorted({p["marca"] for p in lista}, key=str.lower))
        chips = f"""<div class="filters"><div class="wrap">
  <div class="filter-top">
   <label class="q">{IC['search']}<span class="sr-only">Buscar</span><input type="search" data-k="q" placeholder="Perfume, marca ou nota"></label>
   <button class="btn btn-ghost filtrar" type="button" id="filtrar" aria-expanded="false" aria-controls="filtros">Filtrar<span data-n-filtros></span></button>
   <label class="ord"><span class="sr-only">Ordenar</span><select data-k="ordem"><option value="destaque">Destaques</option><option value="desconto">Maior desconto</option><option value="menor">Menor preço</option><option value="maior">Maior preço</option><option value="nome">Nome (A–Z)</option></select></label>
  </div>
  <div class="chips" role="group" aria-label="Filtros rápidos">{g}{c}<button class="chip" type="button" data-f="fav" aria-pressed="false">Favoritos<span data-fav-count></span></button></div>
  <div class="filter-row" id="filtros">
   <label><span>Família olfativa</span><select data-k="familia"><option value="">Todas</option>{fams}</select></label>
   <label><span>Orçamento</span><select data-k="preco"><option value="">Qualquer</option><option value="0-200">Até R$ 200</option><option value="0-300">Até R$ 300</option><option value="0-500">Até R$ 500</option><option value="500-800">R$ 500 a 800</option><option value="800-99999">Acima de R$ 800</option></select></label>
   <label><span>Marca</span><select data-k="marca"><option value="">Todas</option>{marcas}</select></label>
   <label><span>Ocasião</span><select data-k="ocasiao"><option value="">Qualquer</option><option value="dia">Dia a dia</option><option value="trabalho">Trabalho</option><option value="encontros">Encontros e noite</option><option value="festas">Festas e eventos</option><option value="calor">Calor e praia</option></select></label>
  </div>
 </div></div>"""
    cards = "".join(card(p, origem, i) for i, p in enumerate(lista))
    return f"""{chips}
<div class="wrap" id="catalogo" data-ordem="{ordem}">
 <p class="count" id="count" aria-live="polite">{len(lista)} perfumes</p>
 <div class="grid">{cards}</div>
 <div class="mais"><button class="btn btn-ghost" id="mais" type="button" hidden>Ver mais perfumes</button></div>
 <div class="empty" id="vazio" hidden><p>Nenhum perfume com esses filtros.</p><button class="btn btn-ghost" id="limpar" type="button" style="margin-top:12px">Limpar filtros</button></div>
</div>"""


def faixa_canal(origem="faixa"):
    return f"""<section class="section dark"><div class="wrap"><div class="cta-band">
 <div><p class="eyebrow">{ZAP.capitalize()} de ofertas</p><h2>As melhores ofertas conferidas, direto no seu WhatsApp</h2>
 <p class="lead">Quando um perfume bom entra em promoção, ele vai para o {ZAP} com o preço conferido e o link da loja. É grátis, os outros participantes não veem o seu número e você sai quando quiser.</p></div>
 <a class="btn btn-gold" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="{origem}">{IC['wpp']} Entrar no {ZAP}</a>
</div></div></section>"""


def secao_zap(ofertas):
    """Mostra, com ofertas reais do dia, como a mensagem chega no WhatsApp."""
    balao = ""
    for p in ofertas[:2]:
        o = p["melhor"]
        balao += f'<div class="zp-msg"><img src="{foto(p)}" alt="" width="150" height="180" loading="lazy"><div><strong>{E(p["nome"])}</strong><p>{E(p["marca"])}</p><p><s>{brl(o["de"])}</s> <b>{brl(o["por"])}</b> <i>{p["pct"]}% OFF</i></p><span>Link da loja + preço conferido</span></div></div>'
    return f"""<section class="section zap-sec" aria-labelledby="t-zap"><div class="wrap zap-grid">
 <div><p class="eyebrow">Grátis no WhatsApp</p><h2 id="t-zap">O perfume baixou?<br><em>Você fica sabendo.</em></h2>
 <p class="lead">As melhores ofertas chegam prontas no {ZAP}: preço conferido, tamanho e o link da loja.</p>
 <ul class="zap-list"><li>{IC['check']} Só oferta e novidade, sem conversa de grupo</li><li>{IC['check']} Os outros participantes não veem o seu número</li><li>{IC['check']} Você sai quando quiser</li></ul>
 <a class="btn btn-zap" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="home_destaque">{IC['wpp']} Entrar no {ZAP} de ofertas</a></div>
 <div class="zp" aria-label="Exemplo de mensagens com ofertas de {data_br(ULTIMA)[:5]}"><div class="zp-top"><span>C&amp;B</span><div><strong>C&amp;B Parfums</strong><small>Exemplo com ofertas de {data_br(ULTIMA)[:5]}</small></div></div>{balao}</div>
</div></section>"""


def bloco_vip(origem, titulo="Quer saber quando baixar?", texto=f"Entre no {ZAP} de ofertas no WhatsApp e receba as melhores ofertas conferidas. É grátis."):
    return f"""<div class="vip-box"><div><strong>{titulo}</strong><p>{texto}</p></div>
 <a class="btn btn-gold" href="{WHATSAPP}" target="_blank" rel="noopener" data-wpp="{origem}">{IC['wpp']} Entrar no {ZAP}</a></div>"""


def pg_home():
    ofertas = sorted([p for p in PERF if p["pct"] >= OFERTA_MIN], key=lambda p: -p["pct"])
    destaque = ([p for p in ofertas if not velho(p["melhor"])] + ofertas)[:8]  # na vitrine, só preço conferido há pouco
    rep = lambda f: next((p for p in PERF if f(p)), PERF[0])
    tiles = []
    usados = set()
    pref = {"perfumes-masculinos": "le-male-le-parfum", "perfumes-femininos": "good-girl", "perfumes-compartilhaveis": "khamrah",
            "perfumes-arabes": "club-de-nuit-intense-man", "perfumes-importados": "invictus-victory-absolu",
            "perfumes-inspirados-em-nicho": "liquid-brun", "perfumes-nacionais": "fervo-intenso"}
    for slug, rot, h1, _, _, f in CATEGORIAS:
        lista = [p for p in PERF if f(p)]
        if not lista:
            continue
        r = BY.get(pref.get(slug)) if BY.get(pref.get(slug)) in lista else next((p for p in lista if p["slug"] not in usados), lista[0])
        usados.add(r["slug"])
        tiles.append(f'<a class="tile" href="{url(slug + "/")}"><img src="{foto(r)}" alt="" width="150" height="180" loading="lazy"><strong>{rot}</strong><span>{len(lista)} perfumes</span></a>')
    tiles.append(f'<a class="tile" href="{url("ofertas/")}"><img src="{foto(destaque[0])}" alt="" width="150" height="180" loading="lazy"><strong>Melhores ofertas</strong><span>{len(ofertas)} com {OFERTA_MIN}% ou mais</span></a>')
    fams = ""
    for k, n, d in FAMILIAS:
        c = sum(1 for p in PERF if k in p["familias"])
        if c:
            fams += f'<a class="fam" href="{url("perfumes/?familia=" + k)}"><strong>{n}</strong><p>{d}</p><span>{c} perfumes →</span></a>'
    sels = ""
    for slug, rot, h1, desc, f in SELECOES:
        c = sum(1 for p in PERF if f(p))
        if c:
            sels += f'<a class="sel" href="{url("selecao/" + slug + "/")}"><strong>{rot}</strong><p>{desc}</p><span>{c} perfumes →</span></a>'
    hero_p = BY.get("liquid-brun")
    cap = f'<a class="hero-cap" href="{url("perfume/liquid-brun/")}">Na imagem: Liquid Brun, French Avenue →</a>' if hero_p else ""
    ld = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "C&B Parfums", "url": DOMINIO + "/",
         "potentialAction": {"@type": "SearchAction", "target": DOMINIO + "/perfumes/?q={busca}", "query-input": "required name=busca"}},
        {"@context": "https://schema.org", "@type": "Organization", "name": "C&B Parfums", "url": DOMINIO + "/",
         "logo": DOMINIO + "/assets/favicon.svg", "sameAs": [INSTAGRAM, TIKTOK]},
    ]
    pre = (f'<link rel="preload" as="image" type="image/avif" media="(max-width:759px)" imagesrcset="{url("assets/hero-m480.avif")} 480w, {url("assets/hero-m780.avif")} 780w" imagesizes="100vw">'
           f'<link rel="preload" as="image" type="image/avif" media="(min-width:760px)" imagesrcset="{url("assets/hero-1200.avif")} 1200w, {url("assets/hero-1672.avif")} 1672w" imagesizes="100vw">')
    h = head("C&B Parfums | Perfumes originais com preço conferido",
             "Curadoria de perfumes originais: importados, árabes e nacionais, com o preço conferido no Mercado Livre, a loja que vende e ofertas selecionadas.",
             "", ld=ld, extra=pre) + topo()
    h += f"""
<section class="hero">
 <div class="hero-media"><picture>
  <source media="(max-width:759px)" type="image/avif" srcset="{url('assets/hero-m480.avif')} 480w, {url('assets/hero-m780.avif')} 780w" sizes="100vw">
  <source media="(max-width:759px)" type="image/webp" srcset="{url('assets/hero-m480.webp')} 480w, {url('assets/hero-m780.webp')} 780w" sizes="100vw">
  <source type="image/avif" srcset="{url('assets/hero-1200.avif')} 1200w, {url('assets/hero-1672.avif')} 1672w" sizes="100vw">
  <img src="{url('assets/hero-1200.webp')}" srcset="{url('assets/hero-1200.webp')} 1200w, {url('assets/hero-1672.webp')} 1672w" sizes="100vw" width="1672" height="941" alt="Frasco do perfume Liquid Brun sobre pedra travertino, com canela, baunilha e âmbar" fetchpriority="high">
 </picture></div>
 <div class="wrap hero-copy">
  <h1>Grandes fragrâncias.<br><em>Escolhas inteligentes.</em></h1>
  <p class="lead">Perfumes originais, com o preço conferido e a loja que vende cada um.</p>
  <div class="hero-ctas">
   <a class="btn btn-gold" href="{url('ofertas/')}">Ver ofertas</a>
   <a class="btn btn-line" href="{url('descubra/')}">Descobrir meu perfume</a>{f'<a class="btn btn-amz so-pc" href="{url("amazon/")}">Perfumes na Amazon</a>' if V4 else ''}
  </div>
  {cap}
 </div>
</section>
<div class="trust-strip"><div class="wrap"><ul>
 <li>{IC['check']} Perfumes originais</li>
 <li>{IC['check']} Lojas oficiais e bem avaliadas</li>
 <li>{IC['check']} Preços conferidos em {data_br(ULTIMA)[:5]}</li>
 <li>{IC['check']} Você compra direto na loja</li>
</ul></div></div>
{secao_loja()}{secao_quiz()}

<section class="section" aria-labelledby="t-ofertas"><div class="wrap">
 <div class="section-head"><div><h2 id="t-ofertas">Os melhores <em>descontos</em> agora</h2>
 <p class="lead">Preços do Mercado Livre conferidos em {data_br(ULTIMA)}. Podem mudar a qualquer momento; o valor que vale é o da loja.</p></div>
 <a class="more" href="{url('ofertas/')}">Ver todas as {len(ofertas)} ofertas</a></div>
 <div class="rail">{''.join(card(p, 'home_ofertas', 9, rico=True) for p in destaque)}</div>
</div></section>
{vitrine_amazon()}{secao_zap(destaque)}
{secao_preco()}
{secao_orcamento()}

<section class="section" style="padding-top:8px" aria-labelledby="t-cat"><div class="wrap">
 <div class="section-head"><div><h2 id="t-cat">Explore por <em>categoria</em></h2></div>
 <a class="more" href="{url('perfumes/')}">Ver todos os perfumes</a></div>
 <div class="tiles">{''.join(tiles)}</div>
</div></section>

<section class="section choc" aria-labelledby="t-fam"><div class="wrap">
 <div class="section-head"><div><h2 id="t-fam">Pelo cheiro que você <em>gosta</em></h2>
 <p class="lead">Classificamos cada perfume pelas suas notas principais. Escolha uma família e veja os perfumes dela.</p></div></div>
 <div class="tiles{' rolar' if V4 else ''}">{fams}</div>
</div></section>

<section class="section" aria-labelledby="t-sel"><div class="wrap">
 <div class="section-head"><div><h2 id="t-sel">Um perfume para cada <em>momento</em></h2></div></div>
 <div class="tiles{' rolar' if V4 else ''}">{sels}</div>
</div></section>

{'' if V4 else faixa_canal('home_faixa')}

<section class="section" aria-labelledby="t-comp"><div class="wrap">
 <div class="section-head"><div><h2 id="t-comp">Na dúvida? <em>Compare.</em></h2><p class="lead">Escolha até três perfumes e veja preço, notas e ocasião lado a lado.</p></div><a class="more" href="{url('comparar/')}">Abrir o comparador</a></div>
 <div class="tiles">{''.join(f'<a class="sel" href="{url("comparar/" + slug_par(a, b) + "/")}"><strong>{E(a["nome"])} <em class="vs">ou</em> {E(b["nome"])}</strong><span>Comparar →</span></a>' for a, b in pares_validos()[:4])}</div>
</div></section>

<section class="section" aria-labelledby="t-como"><div class="wrap">
 <div class="section-head"><div><h2 id="t-como">Curadoria aqui, <em>compra na loja</em></h2></div>
 <a class="more" href="{url('sobre/')}">Nossa metodologia</a></div>
 <div class="steps">
  <div class="step"><h3>Selecionamos</h3><p>Escolhemos perfumes originais, de marcas conhecidas e de casas árabes e nacionais, vendidos por lojas oficiais ou bem avaliadas.</p></div>
  <div class="step"><h3>Conferimos</h3><p>Conferimos o preço de cada link com frequência e mostramos a data. Só chamamos de oferta o que está com {OFERTA_MIN}% ou mais de desconto, sem depender de cupom.</p></div>
  <div class="step"><h3>Você compra na loja</h3><p>O botão leva direto ao anúncio. A venda, o pagamento, a entrega e o atendimento são da loja que vende no Mercado Livre.</p></div>
 </div>
 <p class="disclosure">Transparência: quando você compra por um link da C&amp;B Parfums, podemos receber uma comissão do Mercado Livre ou da Amazon, sem custo extra para você. Isso não muda o preço nem a nossa seleção.</p>
</div></section>
"""
    write("index.html", h + rodape())


def pg_lista(path, title, h1, desc, lista, origem, eyebrow, crumb, intro_extra="", ordem="destaque", genero=True, nome_ld=None):
    ld = [ld_crumbs(*crumb), ld_lista(lista, nome_ld or h1)]
    h = head(title + " | C&B Parfums", desc, path, ld=ld) + topo("ofertas" if path == "ofertas/" else "perfumes")
    h += f"""<section class="page-head"><div class="wrap">
 {crumbs(*[(c[0], c[1]) if i < len(crumb) - 1 else (None, c[1]) for i, c in enumerate(crumb)])}
 <p class="eyebrow">{eyebrow}</p><h1>{E(h1)}</h1><p class="lead">{E(desc)}</p>{intro_extra}
</div></section>
{catalogo(lista, origem, ordem=ordem, mostrar_genero=genero)}
<div style="height:56px"></div>
{faixa_canal('lista_' + path.strip('/').replace('/', '_'))}"""
    write(path + "index.html", h + rodape())


def pg_perfume(p):
    path = f"perfume/{p['slug']}/"
    fams = " · ".join(FAM_NOME[f] for f in p["familias"][:3])
    est = " e ".join(EST_ROT[e] for e in p["estacoes"]) if p["estacoes"] else "Ano todo"
    notas = "".join(f"<li>{E(n.strip())}</li>" for n in p["notas"].split(","))
    insp = f'<p class="insp">✦ {E(p["insp"][0])} {E(p["insp"][1])}, da {E(p["insp"][2])}</p>' if p["insp"] else ""
    ofs = ""
    com_ml = {o["tamanho"] for o in p["ok"]}
    so_amz = [{**a, "status": "so_amazon"} for a in p["amz"] if a["tamanho"] not in com_ml]
    na_amazon = {a["tamanho"] for a in so_amz}
    for o in sorted([o for o in p["ofertas"] if o["status"] == "ok" or o["tamanho"] not in na_amazon] + so_amz, key=lambda o: (int((re.findall(r"\d+", o["tamanho"]) or ["0"])[0]), o.get("ref", 9e9))):
        if o["status"] == "so_amazon":
            ofs += f"""<div class="offer">
 <div class="offer-top"><span class="offer-size">{E(o['tamanho'] or p['tipo'])} <span class="offer-site site-amazon">Amazon</span></span></div>
 <p class="offer-meta">O preço de hoje aparece direto no anúncio.</p>
 {link_oferta(p, o, 'btn btn-amz btn-block' if V4 else 'btn btn-gold btn-block', 'Ver preço na Amazon ' + IC['out'], 'pagina_perfume')}
</div>"""
            continue
        na_amz = next((a for a in p["amz"] if a["tamanho"] == o["tamanho"]), None)
        extra = link_oferta(p, na_amz, "btn btn-amz btn-block", "Ver preço na Amazon " + IC["out"], "pagina_perfume") if na_amz else ""
        if o["status"] != "ok":
            ofs += f'<div class="offer off"><div class="offer-top"><span class="offer-size">{E(o["tamanho"] or "Frasco")}</span></div><p class="offer-meta">Indisponível na última conferência.</p></div>'
            continue
        pct = f'<span class="offer-pct">-{o["pct"]}%</span>' if o["pct"] >= 5 else ""
        if o.get("mais_barato"):
            pct = '<span class="offer-best">Mais barato</span>' + pct
        meta = []
        if o.get("parcelas"):
            meta.append(E(o["parcelas"]))
        if o.get("vendedor"):
            selo = f' <span class="selo{" lider" if o.get("selo") == "lider" else ""}">{SELO[o["selo"]]}</span>' if o.get("selo") else ""
            meta.append(f'Vendido por <b>{E(o["vendedor"])}</b>{selo}' + (" na última conferência. O Mercado Livre pode trocar o vendedor deste anúncio: confira o nome antes de comprar." if V4 and o["url"] in SOLTOS else ""))
        if o.get("obs"):
            meta.append(E(o["obs"]))
        meta.append(f'<span class="price-date">Preço conferido em {data_br(o["conferido"])}</span>')
        ofs += f"""<div class="offer" data-conferido="{o['conferido']}">
 <div class="offer-top"><span class="offer-size">{E(o['tamanho'] or p['tipo'])} <span class="offer-site site-{o['loja']}">{LOJA[o['loja']]}</span></span><span>{pct}</span></div>
 <p class="offer-price">{preco_html(o)}</p>
 <p class="offer-meta">{'<br>'.join(meta)}</p>
 {link_oferta(p, o, 'btn btn-gold btn-block', ("Ver na Amazon" if o.get("loja") == "amazon" else "Ver no Mercado Livre") + ' ' + IC['out'], 'pagina_perfume')}{extra}
</div>"""
    com_hist = sorted(p["ok"], key=lambda o: (ml_de(o["tamanho"]) or 0, o["loja"] != "ml"))
    tabs, panes = "", ""
    for k, o in enumerate(com_hist):
        rot = (o["tamanho"] or "Frasco") + (f' · {LOJA[o["loja"]]}' if len({q["loja"] for q in com_hist}) > 1 else "")
        tabs += f'<button class="chip" type="button" role="tab" id="ht-{k}" aria-controls="hp-{k}" aria-selected="{"true" if k == 0 else "false"}" aria-pressed="{"true" if k == 0 else "false"}">{E(rot)}</button>'
        panes += f'<div role="tabpanel" id="hp-{k}" aria-labelledby="ht-{k}"{"" if k == 0 else " hidden"}>{"<p class=low>Menor preço que já registramos</p>" if menor_registrado(o) else ""}{grafico(o, o["tamanho"])}</div>'
    hist_html = f"""<section class="hist" aria-labelledby="t-hist"><h2 id="t-hist">Histórico de preço</h2>
 {f'<div class="chips" role="tablist" aria-label="Tamanho" data-tabs>{tabs}</div>' if len(com_hist) > 1 else ''}{panes}
 <p class="note-small">Valores que conferimos no anúncio de cada link, sem cupom e sem o desconto do Pix.</p></section>"""
    alvo_html = f"""<section class="alvo" id="preco-desejado" aria-labelledby="t-alvo" data-alvo="{p['slug']}" data-atual="{p['preco']}" data-nome="{E(p['nome'])}">
 <h2 id="t-alvo">Quanto você quer pagar?</h2>
 <p class="note-small">Menor preço agora: <b>{brl(p['preco'])}</b>. O valor fica salvo neste aparelho, e avisamos aqui no site quando o preço chegar nele.</p>
 <form class="alvo-form"><label><span class="sr-only">Preço desejado em reais</span><span class="rs" aria-hidden="true">R$</span><input type="text" inputmode="decimal" name="v" placeholder="{int(p['preco'] * .9)}" autocomplete="off"></label><button class="btn btn-ink" type="submit">Salvar</button></form>
 <p class="alvo-msg" role="status" aria-live="polite"></p>
 <button class="linkish alvo-del" type="button" hidden>Remover preço desejado</button></section>"""
    trust = "".join(f"<li>{E(c)}</li>" for c in p["confianca"])
    trust = f'<ul class="trust" aria-label="No Mercado Livre">{trust}</ul>' if trust else ""

    def sim_score(q):
        s = len(set(q["familias"][:3]) & set(p["familias"][:3])) * 2 + (q["familias"][0] == p["familias"][0]) * 2
        if p["insp"] and q["insp"] and p["insp"][1] == q["insp"][1]:
            s += 6
        comp = q["genero"] == p["genero"] or "compartilhavel" in (q["genero"], p["genero"])
        return s + (1 if comp else -5)
    comps = "".join(f'<a class="chip" href="{url("comparar/" + slug_par(a, b) + "/")}">{E(a["nome"])} ou {E(b["nome"])}</a>' for a, b in pares_validos() if p in (a, b))
    comps = f'<div class="cmp-links"><p class="note-small"><b>Comparar:</b></p><div class="chips">{comps}</div></div>' if comps else ""
    sim = sorted((q for q in PERF if q is not p), key=lambda q: (-sim_score(q), q["ordem"]))[:4]
    desc = f"{p['nome']} ({p['marca']}): {p['frase']} Notas: {p['notas']}. " + (f"Melhor preço conferido: {brl(p['preco'])}." if p["preco"] else "")
    title = f"{p['nome']} {p['marca']}" + (f": {p['pct']}% OFF" if p["pct"] >= OFERTA_MIN else ": preço e notas")
    offers_ld = [{"@type": "Offer", "url": o["url"], "priceCurrency": "BRL", "price": f'{o["ref"]:.2f}',
                  "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition",
                  **({"seller": {"@type": "Organization", "name": o["vendedor"]}} if o.get("vendedor") else {})} for o in p["ok"]]
    ld = [ld_crumbs(("perfumes/", "Perfumes"), (path, p["nome"])),
          {"@context": "https://schema.org", "@type": "Product", "name": p["nome"], "brand": {"@type": "Brand", "name": p["marca"]},
           "image": foto(p, "jpg", True), "description": f"{p['frase']} Notas principais: {p['notas']}.",
           "category": "Perfume", "offers": offers_ld}]
    tem = V4 and dentro.frasco(p["slug"]) and p["nome"] in dentro.PIR
    media = dentro.palco(p, BASE, foto(p).replace(".webp", "-f.webp")) if tem else f"""<div class="pdp-media"><img src="{foto(p)}" alt="Frasco do perfume {E(p['nome'])}, de {E(p['marca'])}" width="300" height="360" fetchpriority="high"></div>"""
    if tem:
        fatos = f"""{dentro.pra_voce(p, FAM_NOME)}
  {dentro.piramide(p, BASE)}
  <dl class="facts">
   <div><dt>Família olfativa</dt><dd>{fams}</dd></div>
   <div><dt>Intensidade</dt><dd>{INT_ROT[p['intensidade']]} <small>(pela concentração)</small></dd></div>
   <div class="wide"><dt>Clima</dt><dd>{est}</dd></div>
  </dl>
  <p class="note-small">As notas são as do Fragrantica. O jeito de descrever o cheiro, a família e a intensidade são a nossa leitura delas. Fixação e projeção variam com a pele e o clima.</p>"""
    else:
        fatos = f"""<dl class="facts">
   <div class="wide"><dt>Notas principais</dt><dd><ul class="notes">{notas}</ul></dd></div>
   <div><dt>Família olfativa</dt><dd>{fams}</dd></div>
   <div><dt>Intensidade</dt><dd>{INT_ROT[p['intensidade']]} <small>(pela concentração)</small></dd></div>
   <div><dt>Ideal para</dt><dd>{E(p['ocasiao'])}</dd></div>
   <div><dt>Clima</dt><dd>{est}</dd></div>
  </dl>
  <p class="note-small">A família e a intensidade são a nossa classificação a partir das notas principais e da concentração. Fixação e projeção variam com a pele e o clima.</p>"""
    h = head(title + " | C&B Parfums", desc, path, img=foto(p, "jpg", True), ld=ld) + topo("perfumes")
    h += f"""<div class="wrap"><div class="pdp">
 {media}
 <div>
  {crumbs(('perfumes/', 'Perfumes'), (None, p['nome']))}
  <p class="brand">{E(p['marca'])}</p>
  <h1>{E(p['nome'])}</h1>
  <p class="type">{E(p['tipo'])} · {GEN_ROT[p['genero']]}</p>
  {insp}
  <p class="frase">{E(p['frase'])}</p>
  <div class="actions">
   <button class="btn btn-ghost fav-big fav" type="button" data-slug="{p['slug']}" aria-pressed="false">{IC['heart']} Favoritar</button>
   <button class="btn btn-ghost cmp cmp-big" type="button" data-slug="{p['slug']}" data-nome="{E(p['nome'])}" aria-pressed="false">{IC['scale']} Comparar</button>
   <button class="btn btn-ghost only-ic" type="button" data-share aria-label="Compartilhar">{IC['share']}</button>
  </div>
  <h2 class="sr-only">Ofertas</h2>
  <div class="offers">{ofs}</div>
  {trust}
  {fatos}
  {hist_html}
  {alvo_html}
  {comps}
  {bloco_vip('pagina_perfume')}
  <p class="disclosure">A venda, o pagamento, a entrega e o atendimento são feitos pela loja no Mercado Livre ou na Amazon. Podemos receber uma comissão quando você compra pelo link, sem custo extra para você.</p>
 </div>
</div></div>
<section class="section" style="padding-top:20px"><div class="wrap">
 <div class="section-head"><div><h2>Perfumes <em>semelhantes</em></h2></div><a class="more" href="{url('perfumes/?familia=' + p['familias'][0])}">Mais da família {FAM_NOME[p['familias'][0]].lower()}</a></div>
 <div class="grid">{''.join(card(q, 'semelhantes', 9) for q in sim)}</div>
</div></section>"""
    write(path + "index.html", h + rodape(f'<script src="{url("assets/dentro.js")}?v={hashlib.md5(open(os.path.join(dentro.V4, "dentro.js"), "rb").read()).hexdigest()[:8]}" defer></script>' if tem else ""))


def pg_fora(p):
    """Perfume sem link funcionando: a página (e o endereço no Google) continua, com o aviso e opções parecidas."""
    path = f"perfume/{p['slug']}/"
    sim = sorted(PERF, key=lambda q: (-(len(set(q["familias"][:3]) & set(p["familias"][:3])) * 2 + (6 if p["insp"] and q["insp"] and p["insp"][1] == q["insp"][1] else 0)
                                        + (1 if q["genero"] == p["genero"] else -5)), q["ordem"]))[:4]
    notas = "".join(f"<li>{E(n.strip())}</li>" for n in p["notas"].split(","))
    insp = f'<p class="insp">{E(p["insp"][0])} {E(p["insp"][1])}, da {E(p["insp"][2])}</p>' if p["insp"] else ""
    ld = [ld_crumbs(("perfumes/", "Perfumes"), (path, p["nome"]))]
    h = head(f"{p['nome']} {p['marca']}: notas e perfumes parecidos | C&B Parfums", f"{p['nome']} ({p['marca']}): {p['frase']} Notas: {p['notas']}.", path, img=foto(p, "jpg", True), ld=ld) + topo("perfumes")
    h += f"""<div class="wrap"><div class="pdp">
 <div class="pdp-media"><img src="{foto(p)}" alt="Frasco do perfume {E(p['nome'])}, de {E(p['marca'])}" width="300" height="360" fetchpriority="high"></div>
 <div>
  {crumbs(('perfumes/', 'Perfumes'), (None, p['nome']))}
  <p class="brand">{E(p['marca'])}</p><h1>{E(p['nome'])}</h1><p class="type">{E(p['tipo'])} · {GEN_ROT[p['genero']]}</p>{insp}
  <p class="frase">{E(p['frase'])}</p>
  <div class="offer off"><p class="offer-size">Sem oferta confiável agora</p><p class="offer-meta">O anúncio que indicávamos saiu do ar. Assim que acharmos outra loja boa, ele volta com o preço.</p></div>
  {bloco_vip('perfume_indisponivel', 'Quer saber quando voltar?', f'As novidades e as melhores ofertas vão para o {ZAP} no WhatsApp. É grátis.')}
  <dl class="facts"><div class="wide"><dt>Notas principais</dt><dd><ul class="notes">{notas}</ul></dd></div><div class="wide"><dt>Ideal para</dt><dd>{E(p['ocasiao'])}</dd></div></dl>
 </div></div></div>
<section class="section" style="padding-top:20px"><div class="wrap"><div class="section-head"><h2>Disponíveis e <em>parecidos</em></h2></div>
 <div class="grid">{''.join(card(q, 'indisponivel_semelhantes', 9) for q in sim)}</div></div></section>"""
    write(path + "index.html", h + rodape())


def dados_js():
    """Dados dos perfumes para favoritos, comparador e preços desejados (carregado só nessas páginas)."""
    out = []
    for p in PERF:
        m = melhor_por_ml(p)
        o = p["melhor"]
        sv = [v for q in p["ok"] if q["url"] == o["url"] for _, v in serie(q)]
        out.append({"s": p["slug"], "n": p["nome"], "m": p["marca"], "t": p["tipo"].split(" · ")[0], "g": GEN_ROT[p["genero"]], "nt": p["notas"],
                    "oc": p["ocasiao"], "f": " · ".join(FAM_NOME[f] for f in p["familias"][:3]), "i": INT_ROT[p["intensidade"]],
                    "cl": " e ".join(EST_ROT[e] for e in p["estacoes"]) if p["estacoes"] else "Ano todo",
                    "l": f'{p["insp"][1]}, da {p["insp"][2]}' if p["insp"] else "", "img": foto(p), "p": p["preco"],
                    "ml": [round(m[0], 2), m[2]] if m else None, "h": [min(sv), max(sv), len(sv)] if sv else None,
                    "o": [{"t": q["tamanho"], "l": q["loja"], "v": q.get("vendedor", ""), "s": SELO.get(q.get("selo"), ""), "r": q["ref"],
                           "d": q["de"] if q.get("pct", 0) >= 5 else None, "pc": q["pct"], "u": q["url"], "c": q["conferido"][:10]}
                          for q in sorted(p["ok"], key=lambda q: q["ref"])], "b": o["url"]})
    json.dump(out, open(os.path.join(ASSETS, "catalogo.json"), "w"), ensure_ascii=False, separators=(",", ":"))


def ver_dados():
    return hashlib.md5(open(os.path.join(ASSETS, "catalogo.json"), "rb").read()).hexdigest()[:8]


def pg_favoritos():
    h = head("Favoritos e preços desejados | C&B Parfums", "Seus perfumes favoritos e os preços que você quer pagar, salvos neste aparelho.", "favoritos/", noindex=True) + topo("favoritos")
    h += f"""<section class="page-head"><div class="wrap">{crumbs((None, 'Favoritos'))}<h1>Seus <em>favoritos</em></h1>
<p class="lead">Ficam salvos só neste aparelho, sem cadastro. Os preços são da nossa última conferência.</p></div></section>
<div class="wrap" id="favs" data-json="{url('assets/catalogo.json')}?v={ver_dados()}" data-base="{url('perfume/')}">
 <section id="sec-alvo" hidden><h2>Preços desejados</h2><div class="alvos" id="lista-alvo"></div></section>
 <section id="sec-fav" hidden><div class="fav-head"><h2>Favoritos</h2><button class="btn btn-ghost" type="button" id="fav-share">{IC['share']} Compartilhar lista</button></div><div class="grid" id="lista-fav"></div></section>
 <div class="empty" id="fav-vazio" hidden><p>Você ainda não salvou nenhum perfume. Toque no coração de um perfume para guardar aqui.</p><div class="hero-ctas"><a class="btn btn-ink" href="{url('ofertas/')}">Ver ofertas</a><a class="btn btn-ghost" href="{url('descubra/')}">Fazer o teste</a></div></div>
 <noscript><p class="empty">Os favoritos precisam de JavaScript.</p></noscript>
 {bloco_vip('favoritos')}
</div><div style="height:56px"></div>"""
    write("favoritos/index.html", h + rodape(f'<script src="{url("assets/lista.js")}?v={ver("lista.js")}" defer></script>'))


def linha(nome):
    """Linha do perfume (Asad, Khamrah, Invictus...) para não repetir a mesma família no topo do teste."""
    w = slugify(nome).split("-")
    return "-".join(w[:2]) if len(w) > 1 and len(w[0]) <= 3 else w[0]


def pg_descubra():
    dados = [{"nome": p["nome"], "marca": p["marca"], "genero": p["genero"], "familias": p["familias"], "ocasioes": p["ocasioes"],
              "estacoes": p["estacoes"], "intensidade": p["intensidade"], "preco": p["preco"], "pct": p["pct"], "tipo": p["tipo"].split(" · ")[0],
              "notas": p["notas"], "ocasiaoTxt": p["ocasiao"], "unissex": p["nome"] in D.get("UNISSEX", set()),
              "refs": [k for k, _n, _m, lst in D.get("REFS_FAMOSOS", []) if p["nome"] in lst],
              "cats": p["cats"], "linha": linha(p["nome"]),
              "lembra": f'{p["insp"][0]} {p["insp"][1]}, da {p["insp"][2]}' if p["insp"] else "",
              "img": foto(p), "url": url("perfume/" + p["slug"] + "/"), "slug": p["slug"],
              "of": {"u": p["melhor"]["url"], "t": p["melhor"]["tamanho"], "v": p["melhor"].get("vendedor", ""), "r": p["melhor"]["ref"], "l": p["melhor"]["loja"], "pc": p["melhor"]["pct"]}} for p in PERF]
    nomes = {p["nome"] for p in PERF}
    refs = {k: [k, n, m] for k, n, m, lst in D.get("REFS_FAMOSOS", []) if nomes & set(lst)}
    fam = [[k, n, d.split(".")[0]] for k, n, d in FAMILIAS if any(k in p["familias"] for p in PERF)]
    j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    h = head("Descubra seu perfume ideal | C&B Parfums",
             "Teste rápido de 8 perguntas: diga o que você gosta, onde vai usar e quanto quer investir, e veja os perfumes que mais combinam com você.",
             "descubra/", ld=[ld_crumbs(("descubra/", "Descubra seu perfume"))]) + topo("descubra")
    h += f"""<section class="page-head" style="padding-bottom:0"><div class="wrap">
 {crumbs((None, 'Descubra seu perfume ideal'))}
 <p class="eyebrow">Teste de 1 minuto</p><h1>Descubra seu perfume ideal</h1>
 <p class="lead">Oito perguntas rápidas sobre o seu gosto. No final, mostramos os perfumes do site que mais combinam com você e explicamos o porquê.</p>
</div></section>
<div class="wrap"><div class="quiz" id="quiz" data-catalogo="{url('perfumes/')}" data-wpp="{WHATSAPP}" data-zap="{ZAP}">
 <div class="q-progress" aria-hidden="true"><i></i></div>
 <div id="q-box" aria-live="polite"><noscript><p class="lead">O teste precisa de JavaScript. Você pode <a href="{url('perfumes/')}">ver todos os perfumes</a>.</p></noscript></div>
</div></div>
<script type="application/json" id="quiz-dados">{j(dados)}</script>
<script type="application/json" id="quiz-familias">{j(fam)}</script>
<script type="application/json" id="quiz-refs">{j(list(refs.values()))}</script>"""
    write("descubra/index.html", h + rodape(f'<script src="{url("assets/quiz.js")}?v={ver("quiz.js")}" defer></script>'))


def pg_texto(path, title, desc, h1, eyebrow, corpo, crumb):
    h = head(title + " | C&B Parfums", desc, path, ld=[ld_crumbs((path, crumb))]) + topo("sobre" if path == "sobre/" else "")
    h += f"""<section class="page-head"><div class="wrap">{crumbs((None, crumb))}<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1></div></section>
<div class="wrap"><div class="prose">{corpo}</div></div>"""
    write(path + "index.html", h + rodape())


def pg_institucionais():
    lojas = {}
    for p in PERF:
        for o in p["ok"]:
            if o.get("vendedor"):
                k = slugify(o["vendedor"])
                if k not in lojas or (o.get("selo") and not lojas[k][1]):
                    lojas[k] = (o["vendedor"], o.get("selo", ""))
    lojas_html = "".join(f'<li><b>{E(v)}</b>{" · " + SELO[s] if s else ""}</li>' for v, s in sorted(lojas.values(), key=lambda x: x[0].lower()))
    sobre = f"""
<p class="lead">A C&amp;B Parfums é uma curadoria de perfumaria. Selecionamos perfumes originais, explicamos como cada um é, conferimos os preços e mostramos quem vende. Você decide e compra direto na loja.</p>
<h2>O que fazemos</h2>
<p>Reunimos perfumes importados de grife, perfumes árabes e nacionais que valem a pena, com as informações que ajudam a escolher: notas principais, família olfativa, ocasiões, clima e, quando faz sentido, qual fragrância de nicho ele lembra.</p>
<p>Também mantemos um <a href="{WHATSAPP}" target="_blank" rel="noopener">{ZAP} de ofertas no WhatsApp</a> e publicamos dicas no <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a> e no <a href="{TIKTOK}" target="_blank" rel="noopener">TikTok</a>.</p>
<h2>Metodologia de curadoria</h2>
<ul>
 <li><b>Perfumes originais.</b> Só indicamos anúncios de perfumes originais, de lojas oficiais das marcas ou de lojas bem avaliadas no Mercado Livre, ou vendidos pela própria Amazon.</li>
 <li><b>Preço conferido.</b> Conferimos o preço de cada link com frequência e mostramos a data da conferência em cada oferta. A última foi em {data_br(ULTIMA)}.</li>
 <li><b>Oferta de verdade.</b> Só chamamos de oferta o desconto de {OFERTA_MIN}% ou mais em relação ao preço anterior mostrado pela loja, sem depender de cupom ou de pagamento no Pix. Quando há cupom, avisamos à parte.</li>
 <li><b>Indisponível sai do ar.</b> Se o anúncio é pausado ou o link para de funcionar, o perfume sai do site até voltar.</li>
 <li><b>Classificação olfativa.</b> A família e a intensidade de cada perfume são a nossa classificação a partir das notas principais e da concentração (Eau de Toilette, Eau de Parfum, Parfum). Não publicamos notas de fixação ou projeção sem dados confiáveis.</li>
 <li><b>"Inspirado" e "lembra".</b> Quando dizemos que um perfume lembra outro, falamos do cheiro. São perfumes originais das próprias marcas, com identidade própria.</li>
</ul>
<h2>Lojas que aparecem no site</h2>
<p>Estas são as lojas que vendiam os perfumes indicados na última conferência. Elas não são parceiras da C&amp;B: são lojas do Mercado Livre, e cada uma é responsável pela sua venda.</p>
<ul class="stores">{lojas_html}</ul>
<h2 id="transparencia">Transparência sobre os links</h2>
<p>A C&amp;B Parfums não vende produtos. Os botões "Ver no Mercado Livre" e "Ver na Amazon" levam ao anúncio por um link de afiliado. Se você comprar por ele, a loja pode nos pagar uma comissão. Você não paga nada a mais por isso, e a comissão não decide quais perfumes entram no site.</p>
<p>A venda, o pagamento, a nota fiscal, a entrega, as trocas e o atendimento são responsabilidade da loja e do Mercado Livre ou da Amazon.</p>
<h2>Contato</h2>
<p>Fale com a gente pelo Instagram <a href="{INSTAGRAM}" target="_blank" rel="noopener">@cbparfumss</a>.</p>"""
    pg_texto("sobre/", "Sobre a C&B Parfums", "Quem somos, como selecionamos os perfumes, como conferimos os preços e como funcionam os links de afiliado.",
             "Sobre a C&amp;B Parfums", "Quem somos", sobre, "Sobre")
    priv = f"""
<p class="lead">Atualizada em {datetime.now().strftime('%d/%m/%Y')}.</p>
<h2>Dados que coletamos</h2>
<p>O site não tem cadastro, login nem formulário, e não pedimos seus dados pessoais. Sua escolha no aviso de cookies fica guardada só no seu navegador.</p>
<h2>Favoritos, comparação e preços desejados</h2>
<p>Os perfumes que você salva, compara e os preços que deseja ficam guardados só no seu navegador (armazenamento local). Eles não são enviados para a C&amp;B. Para apagar, desmarque os favoritos ou limpe os dados do site no navegador.</p>
<h2>Serviços de terceiros</h2>
<ul>
 <li><b>Hospedagem:</b> o site é hospedado no GitHub Pages, que registra dados técnicos de acesso, como o endereço IP, para segurança e funcionamento.</li>
 <li><b>Mercado Livre e Amazon:</b> ao clicar em uma oferta, você vai para o Mercado Livre ou para a Amazon, que têm suas próprias políticas de privacidade e usam cookies para identificar que a visita veio de um link de afiliado.</li>
 {'<li><b>Google Analytics 4 (só com o seu consentimento):</b> se você aceitar no aviso de cookies, medimos de forma estatística as visitas, a origem do acesso (por exemplo, Instagram ou TikTok) e os cliques em ofertas e no canal do WhatsApp. Isso usa cookies do Google. Se você recusar, o Google Analytics não é carregado. Você pode mudar a escolha a qualquer momento em “Preferências de cookies”, no rodapé.</li>' if GA_ID else ''}
</ul>
<h2>Contato</h2>
<p>Dúvidas sobre privacidade: fale com a gente pelo Instagram <a href="{INSTAGRAM}" target="_blank" rel="noopener">@cbparfumss</a>.</p>"""
    pg_texto("privacidade/", "Política de privacidade", "Como o site da C&B Parfums trata dados e privacidade.", "Política de privacidade", "Privacidade", priv, "Privacidade")
    termos = f"""
<p class="lead">Atualizados em {datetime.now().strftime('%d/%m/%Y')}.</p>
<h2>O que é o site</h2>
<p>O cbparfumss.com.br é um site de curadoria e indicação de perfumes. A C&amp;B Parfums não vende produtos e não intermedeia pagamentos.</p>
<h2>Preços e disponibilidade</h2>
<p>Os preços, descontos, parcelas e vendedores mostrados são os que conferimos na data indicada. Eles podem mudar a qualquer momento. O preço, o estoque e as condições que valem são sempre os da loja no momento da compra.</p>
<h2>Compras</h2>
<p>A compra é feita no Mercado Livre ou na Amazon, com a loja vendedora. A venda, o pagamento, a nota fiscal, a entrega, a troca, a devolução e o atendimento são responsabilidade da loja e do Mercado Livre ou da Amazon, conforme as regras deles.</p>
<h2>Links de afiliado</h2>
<p>Os links para as lojas são links de afiliado. Podemos receber uma comissão pelas compras feitas por eles, sem custo extra para você.</p>
<h2>Informações sobre os perfumes</h2>
<p>As notas, famílias e ocasiões são informativas. A percepção de um perfume varia com a pele, o clima e o gosto de cada pessoa. Marcas e nomes de perfumes pertencem aos seus donos e aparecem só para identificar os produtos.</p>
<h2>Contato</h2>
<p>Instagram <a href="{INSTAGRAM}" target="_blank" rel="noopener">@cbparfumss</a>.</p>"""
    pg_texto("termos/", "Termos de uso", "Termos de uso do site da C&B Parfums.", "Termos de uso", "Termos", termos, "Termos de uso")


def ml_de(tam):
    m = re.search(r"(\d+)\s*ml", tam or "")
    return int(m.group(1)) if m else None


def melhor_por_ml(p):
    best = None
    for o in p["ok"]:
        ml = ml_de(o.get("tamanho"))
        if ml:
            v = o["ref"] / ml
            if best is None or v < best[0]:
                best = (v, o, ml)
    return best


def pares_validos():
    return [(BY[a], BY[b]) for a, b in PARES if a in BY and b in BY]


def slug_par(a, b):
    return f"{a['slug']}-vs-{b['slug']}"


def veredito(a, b):
    v = []
    comuns = [FAM_NOME[f] for f in a["familias"][:3] if f in b["familias"][:3]]
    if comuns:
        v.append(f"Os dois têm um lado {' e '.join(c.lower() for c in comuns)}, pelas notas principais.")
    if a["insp"] and b["insp"] and a["insp"][1] == b["insp"][1]:
        v.append(f"Os dois lembram o {a['insp'][1]}, da {a['insp'][2]}.")
    barato, caro = sorted((a, b), key=lambda x: x["preco"])
    dif = caro["preco"] - barato["preco"]
    if dif >= 10:
        v.append(f"<b>Preço:</b> o {E(barato['nome'])} sai {brl(dif)} mais barato pelo menor preço conferido ({brl(barato['preco'])} contra {brl(caro['preco'])}).")
    ma, mb = melhor_por_ml(a), melhor_por_ml(b)
    if ma and mb:
        x, y = (a, ma), (b, mb)
        win = min((x, y), key=lambda t: t[1][0])
        v.append(f"<b>Preço por ml:</b> o {E(win[0]['nome'])} rende mais pelo dinheiro ({brl(win[1][0])} por ml no frasco de {win[1][2]} ml).")
    ordem = ["leve", "media", "forte"]
    if a["intensidade"] != b["intensidade"]:
        forte = max((a, b), key=lambda x: ordem.index(x["intensidade"]))
        v.append(f"<b>Intensidade:</b> o {E(forte['nome'])} tende a ser mais marcante, pela concentração ({E(forte['tipo'].split(' · ')[0])}).")
    for est, rot in (("verao", "calor"), ("inverno", "frio")):
        ta, tb = est in a["estacoes"], est in b["estacoes"]
        if ta != tb:
            v.append(f"<b>Para o {rot}:</b> {E((a if ta else b)['nome'])}.")
    oa, ob = set(a["ocasioes"]), set(b["ocasioes"])
    if "trabalho" in oa ^ ob:
        v.append(f"<b>Para trabalhar:</b> {E((a if 'trabalho' in oa else b)['nome'])}.")
    if "encontros" in oa ^ ob:
        v.append(f"<b>Para encontros e noite:</b> {E((a if 'encontros' in oa else b)['nome'])}.")
    if max(a["pct"], b["pct"]) >= OFERTA_MIN:
        d = max((a, b), key=lambda x: x["pct"])
        v.append(f"<b>Desconto agora:</b> o {E(d['nome'])} está com {d['pct']}% OFF na última conferência.")
    return v


def pg_comparar(a, b):
    path = f"comparar/{slug_par(a, b)}/"
    linhas = [
        ("Marca", lambda p: E(p["marca"])),
        ("Concentração", lambda p: E(p["tipo"].split(" · ")[0])),
        ("Para quem", lambda p: GEN_ROT[p["genero"]]),
        ("Notas principais", lambda p: E(p["notas"])),
        ("Família olfativa", lambda p: " · ".join(FAM_NOME[f] for f in p["familias"][:3])),
        ("Intensidade", lambda p: INT_ROT[p["intensidade"]] + " <small>(pela concentração)</small>"),
        ("Ideal para", lambda p: E(p["ocasiao"])),
        ("Clima", lambda p: " e ".join(EST_ROT[e] for e in p["estacoes"]) if p["estacoes"] else "Ano todo"),
        ("Lembra", lambda p: f'{E(p["insp"][1])}, da {E(p["insp"][2])}' if p["insp"] else "—"),
        ("Menor preço conferido", lambda p: f'<b>{brl(p["preco"])}</b>' + (f' · {p["pct"]}% OFF' if p["pct"] >= OFERTA_MIN else "")),
        ("Preço por ml", lambda p: (lambda m: f'{brl(m[0])} ({m[2]} ml)' if m else "—")(melhor_por_ml(p))),
    ]
    tabela = "".join(f"<tr><th scope=\"row\">{r}</th><td>{f(a)}</td><td>{f(b)}</td></tr>" for r, f in linhas)
    cab = "".join(f"""<div class="cmp-head"><a href="{url('perfume/' + p['slug'] + '/')}"><img src="{foto(p)}" alt="Frasco do {E(p['nome'])}" width="300" height="360"></a>
 <p class="card-brand">{E(p['marca'])}</p><h2 class="cmp-name"><a href="{url('perfume/' + p['slug'] + '/')}">{E(p['nome'])}</a></h2>
 <p class="card-price">{preco_html(p['melhor'])}</p>
 {link_oferta(p, p['melhor'], 'btn btn-gold btn-block', 'Ver oferta na loja', 'comparacao')}</div>""" for p in (a, b))
    ver = "".join(f"<li>{x}</li>" for x in veredito(a, b))
    title = f"{a['nome']} ou {b['nome']}: qual escolher?"
    desc = f"Comparação entre {a['nome']} ({a['marca']}) e {b['nome']} ({b['marca']}): notas, família olfativa, intensidade, ocasião e preço conferido."
    h = head(title + " | C&B Parfums", desc, path, ld=[ld_crumbs(("comparar/", "Comparações"), (path, f"{a['nome']} vs {b['nome']}"))]) + topo("perfumes")
    h += f"""<section class="page-head"><div class="wrap">{crumbs(('comparar/', 'Comparações'), (None, a['nome'] + ' vs ' + b['nome']))}
<p class="eyebrow">Comparação</p><h1>{E(a['nome'])} <em class="vs">ou</em> {E(b['nome'])}?</h1>
<p class="lead">Lado a lado, com as notas, a família olfativa, a ocasião e o preço conferido em {data_br(ULTIMA)}.</p></div></section>
<div class="wrap">
 <div class="cmp-grid">{cab}</div>
 <div class="cmp-verdict"><h2>Qual escolher?</h2><ul class="reason">{ver}</ul>
 <p class="note-small">Comparação feita a partir das notas principais, da concentração e dos preços conferidos. A percepção de cada perfume varia com a pele e o clima.</p></div>
 <div class="table-wrap"><table class="cmp-table"><thead><tr><th></th><th scope="col">{E(a['nome'])}</th><th scope="col">{E(b['nome'])}</th></tr></thead><tbody>{tabela}</tbody></table></div>
 {bloco_vip('comparacao')}
</div><div style="height:56px"></div>"""
    write(path + "index.html", h + rodape())
    return path


def pg_comparar_hub(pares):
    itens = "".join(f"""<a class="sel" href="{url('comparar/' + slug_par(a, b) + '/')}"><strong>{E(a['nome'])} <em class="vs">ou</em> {E(b['nome'])}</strong><p>{E(a['marca'])} × {E(b['marca'])}</p><span>Comparar →</span></a>""" for a, b in pares)
    h = head("Comparar perfumes lado a lado: preço, notas e ocasião | C&B Parfums", "Compare até três perfumes lado a lado: preço conferido, notas olfativas, família, intensidade e ocasião de uso.",
             "comparar/", ld=[ld_crumbs(("comparar/", "Comparar perfumes"))]) + topo("comparar")
    ops = "".join(f'<option value="{p["slug"]}">{E(p["nome"])} ({E(p["marca"])})</option>' for p in sorted(PERF, key=lambda p: p["nome"].lower()))
    h += f"""<section class="page-head"><div class="wrap">{crumbs((None, 'Comparar perfumes'))}<h1>Compare até <em>três perfumes</em></h1>
<p class="lead">Preço, notas olfativas e ocasião de uso lado a lado. Os preços são da nossa última conferência.</p></div></section>
<div class="wrap">
 <div id="comparador" data-json="{url('assets/catalogo.json')}?v={ver_dados()}" data-base="{url('perfume/')}">
  <div class="cmp-slots"></div><div class="cmp-out" aria-live="polite"></div>
  <noscript><p class="empty">O comparador precisa de JavaScript. Veja as comparações prontas abaixo.</p></noscript>
 </div>
 <template id="cmp-ops">{ops}</template>
 <div class="section-head" style="margin-top:56px"><h2>Comparações <em>prontas</em></h2></div>
 <div class="tiles">{itens}</div></div><div style="height:56px"></div>"""
    write("comparar/index.html", h + rodape(f'<script src="{url("assets/lista.js")}?v={ver("lista.js")}" defer></script>'))


AMZ_FRENTE = ["Acqua di Giò", "Idôle", "Le Male", "La Nuit Trésor", "Stronger With You", "Power of You", "Invictus Victory", "Stronger With You Intensely", "Armani Code", "Club de Nuit Sillage"]


def da_amazon():
    return sorted([p for p in PERF if p["amz"]], key=lambda p: AMZ_FRENTE.index(p["nome"]) if p["nome"] in AMZ_FRENTE else 99)


def secao_loja():
    """Logo no começo: a pessoa escolhe em que loja quer comprar."""
    if not V4:
        return ""
    return f"""<section class="loja-esc" aria-labelledby="t-loja"><div class="wrap"><h2 id="t-loja">Onde você quer comprar?</h2>
 <div class="loja-b"><a class="loja-ml" href="{url('perfumes/')}"><strong>Mercado Livre</strong><span>{len(PERF)} perfumes, com preço conferido</span></a>
 <a class="loja-amz" href="{url('amazon/')}"><strong>Amazon</strong><span>{len(da_amazon())} perfumes, com o preço de hoje no anúncio</span></a></div>
</div></section>
"""


def vitrine_amazon():
    if not V4:
        return ""
    ps = da_amazon()
    itens = ""
    for i, p in enumerate(ps[:8]):
        t = [a["tamanho"] for a in sorted(p["amz"], key=lambda a: ml_de(a["tamanho"]) or 0)]
        q = p["amz"][-1] if len(p["amz"]) == 1 else sorted(p["amz"], key=lambda a: ml_de(a["tamanho"]) or 0)[len(p["amz"]) // 2]
        tam = t[0] if len(t) == 1 else ", ".join(x.replace(" ml", "") for x in t[:-1]) + " e " + t[-1]
        itens += f"""<article class="card"><a class="card-img" href="{url('perfume/' + p['slug'] + '/')}" tabindex="-1" aria-hidden="true"><img src="{foto(p)}" alt="" width="300" height="360" loading="lazy" decoding="async"></a>
 <div class="card-body"><p class="card-brand">{E(p['marca'])}</p><h3 class="card-name"><a href="{url('perfume/' + p['slug'] + '/')}">{E(p['nome'])}</a></h3>
 <p class="amz-tam">{E(tam)}</p>{link_oferta(p, q, "btn btn-amz", "Ver na Amazon", "home_amazon", i)}</div></article>"""
    return f"""<section class="section amz-home" aria-labelledby="t-amz"><div class="wrap">
 <div class="section-head"><div><h2 id="t-amz">Perfumes na <em>Amazon</em></h2>
 <p class="lead">Prefere comprar na Amazon? Estes têm link direto. O preço de hoje aparece no anúncio.</p></div>
 <a class="more" href="{url('amazon/')}">Ver os {len(ps)} perfumes na Amazon</a></div>
 <div class="rail">{itens}</div>
 <p class="note-small">Como Associado da Amazon, a C&amp;B Parfums ganha com compras qualificadas.</p>
</div></section>
"""


def secao_quiz():
    n = len(PERF)
    ops = [("masculino", "Masculino", "le-male-le-parfum"), ("feminino", "Feminino", "good-girl"), ("todos", "Tanto faz", "khamrah")]
    bts = ""
    for k, t, sl in ops:
        p = BY.get(sl) or PERF[0]
        bts += f'<a class="qz" href="{url("descubra/?genero=" + k)}" data-quiz="{k}"><img src="{foto(p)}" alt="" width="300" height="360" loading="lazy"><strong>{t}</strong></a>'
    return f"""<section class="quiz-home" aria-labelledby="t-quiz"><div class="wrap">
 <div class="quiz-home-t"><h2 id="t-quiz">Qual perfume <em>combina com você?</em></h2>
 <p class="lead">8 perguntas, 1 minuto. No final, 5 perfumes escolhidos entre {n}, com o motivo de cada um.</p></div>
 <div class="quiz-home-q"><p class="qz-n">Pergunta 1 de 8</p><p class="qz-t">Para quem é o perfume?</p><div class="qzs">{bts}</div></div>
</div></section>"""


def secao_preco():
    """Destaque da home: um perfume que hoje está no menor preço registrado (dados reais das conferências)."""
    cand = []
    for p in PERF:
        for o in p["ok"]:
            s_ = [v for _, v in serie(o)]
            if len(s_) >= 6 and menor_registrado(o) and o.get("vendedor"):
                cand.append(((max(s_) - s_[-1]) / max(s_), p, o))
    if not cand:
        p = max(PERF, key=lambda p: len(serie(p["melhor"])))
        o = p["melhor"]
    else:
        _, p, o = max(cand, key=lambda c: c[0])
    rot = f' · {E(o["tamanho"])}' if o["tamanho"] else ""
    return f"""<section class="section track" aria-labelledby="t-track"><div class="wrap track-grid">
 <div class="track-t"><h2 id="t-track">Não deixe uma oportunidade <em>passar.</em></h2>
 <p class="lead">Cada perfume tem o histórico dos preços que conferimos. Salve o valor que você quer pagar: quando voltar ao site, mostramos quais já chegaram nele.</p>
 <div class="hero-ctas"><a class="btn btn-ink" href="{url('favoritos/')}">Meus preços desejados</a></div></div>
 <div class="track-card">
  <div class="track-top"><span>Último preço registrado</span><time datetime="{o['conferido'][:10]}">{data_br(o['conferido'])}</time></div>
  <a class="track-p" href="{url('perfume/' + p['slug'] + '/')}"><img src="{foto(p)}" alt="Frasco do {E(p['nome'])}" width="300" height="360" loading="lazy"><span><small>{E(p['marca'])}{rot}</small><b>{E(p['nome'])}</b><strong>{brl(o['ref'])}</strong></span></a>
  {grafico(o, o["tamanho"])}
  <a class="btn btn-ink btn-block" href="{url('perfume/' + p['slug'] + '/')}#preco-desejado">Definir preço desejado</a>
 </div>
</div></section>"""


def secao_orcamento():
    cols = ""
    piso = 0
    for teto, slug, h1, _ in ORCAMENTOS:
        lista = sorted([p for p in PERF if p["preco"] <= teto], key=lambda p: (-p["pct"], p["ordem"]))
        faixa = [p for p in lista if p["preco"] > piso] or lista  # na home, mostra os da própria faixa para variar
        piso = teto
        if not lista:
            continue
        itens = "".join(f'<li><a href="{url("perfume/" + p["slug"] + "/")}"><img src="{foto(p)}" alt="" width="60" height="72" loading="lazy"><span><b>{E(p["nome"])}</b><small>{E(p["marca"])}</small></span><em>{brl(p["preco"])}</em></a></li>' for p in faixa[:3])
        cols += f'<div class="budget"><p class="eyebrow">Até {brl(teto)}</p><ul>{itens}</ul><a class="more" href="{url(slug + "/")}">Ver os {len(lista)} perfumes</a></div>'
    return f"""<section class="section" style="padding-top:8px" aria-labelledby="t-orc"><div class="wrap">
 <div class="section-head"><div><h2 id="t-orc">Quanto você quer <em>investir?</em></h2>
 <p class="lead">Pelo menor preço conferido em {data_br(ULTIMA)}.</p></div></div>
 <div class="budgets{' rolar' if V4 else ''}">{cols}</div>
</div></section>"""


def pg_404():
    h = head("Página não encontrada | C&B Parfums", "Esta página não existe mais.", "404.html", noindex=True) + topo()
    h += f"""<section class="page-head"><div class="wrap"><p class="eyebrow">Erro 404</p><h1>Página não encontrada</h1>
<p class="lead">O perfume pode ter saído do site, ou o link mudou.</p>
<div class="hero-ctas"><a class="btn btn-ink" href="{url('perfumes/')}">Ver todos os perfumes</a><a class="btn btn-ghost" href="{url('ofertas/')}">Ver ofertas</a></div>
</div></section>"""
    write("404.html", h + rodape())


def sitemap(paths):
    hoje = ULTIMA[:10]
    xs = "".join(f"<url><loc>{DOMINIO}/{p}</loc><lastmod>{hoje}</lastmod></url>" for p in paths)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{xs}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /novo/\nDisallow: /_ferramentas/\n\nSitemap: {DOMINIO}/sitemap.xml\n")


def pg_amazon():
    """Página só com os perfumes da Amazon, sem preço (link dos vídeos). Esperando o ok do Caio."""
    itens = []
    frente = AMZ_FRENTE
    for p in sorted(PERF, key=lambda p: frente.index(p["nome"]) if p["nome"] in frente else 99):
        ls = sorted(AMAZON.get(p["nome"], []), key=lambda a: ml_de(a.get("tamanho", "")) or 0)
        if not ls:
            continue
        lk = lambda a, txt: link_oferta(p, {"url": a["url"], "tamanho": a.get("tamanho", ""), "loja": "amazon", "vendedor": "Amazon.com.br"}, "btn btn-amz" if V4 else "btn btn-gold", txt, "pagina_amazon")
        if len(ls) == 1:
            bts = f'<p class="amz-t">{E(ls[0].get("tamanho", ""))}</p><div class="amz-bts">' + lk(ls[0], "Ver na Amazon " + IC["out"]) + "</div>"
        else:
            bts = '<p class="amz-t">Ver na Amazon em</p><div class="amz-bts n">' + "".join(lk(a, E(a["tamanho"])) for a in ls) + "</div>"
        itens.append(f'''<article class="card" data-g="{p['genero']}">
 <a class="card-img" href="{url('perfume/' + p['slug'] + '/')}" tabindex="-1" aria-hidden="true"><img src="{foto(p)}" alt="" width="300" height="360" loading="lazy" decoding="async"></a>
 <div class="card-body"><p class="card-brand">{E(p['marca'])}</p><h3 class="card-name"><a href="{url('perfume/' + p['slug'] + '/')}">{E(p['nome'])}</a></h3>
 <p class="amz-frase">{E(p['frase'])}</p>{bts}</div></article>''')
    n = len(itens)
    h = head("Perfumes na Amazon | C&B Parfums", f"{n} perfumes originais da nossa seleção que você encontra na Amazon.", "amazon/", noindex=not V4) + topo("amazon")
    h += f'''<section class="section"><div class="wrap">
 {crumbs((None, 'Perfumes na Amazon'))}
 <h1 class="h-lista">Perfumes na Amazon</h1>
 <p class="lead" style="margin-top:10px">{n} perfumes da nossa seleção que você compra direto na Amazon. O preço de hoje aparece no anúncio.</p>
 <div class="chips amz-f" role="group" aria-label="Filtrar"><button class="chip" type="button" data-f="" aria-pressed="true">Todos</button><button class="chip" type="button" data-f="masculino" aria-pressed="false">Masculinos</button><button class="chip" type="button" data-f="feminino" aria-pressed="false">Femininos</button></div>
 <div class="grid amz">{''.join(itens)}</div>
 <p class="disclosure">Como Associado da Amazon, a C&amp;B Parfums ganha com compras qualificadas. A venda, o pagamento e a entrega são feitos pela Amazon, sem custo extra para você.</p>
</div></section>
<style>.amz-f{{margin:18px 0 22px}}.amz .card{{display:flex;flex-direction:column}}.amz .card-body{{display:flex;flex-direction:column;flex:1}}.amz-frase{{font-size:.92rem;color:var(--ink-2);margin:4px 0 14px}}.amz-t{{margin:auto 0 8px;font-size:.9rem;font-weight:600}}.amz-bts{{display:flex;flex-wrap:wrap;gap:6px}}.amz-bts .btn{{flex:1 1 62px;padding-inline:4px;font-size:.92rem;justify-content:center;white-space:nowrap;min-height:48px}}.amz-bts.n .btn{{font-size:.9rem}}.amz h3{{margin:0}}.amz .card[hidden]{{display:none}}</style>
<script>document.querySelectorAll('.amz-f .chip').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.amz-f .chip').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});document.querySelectorAll('.amz .card').forEach(function(c){{c.hidden=!!b.dataset.f&&c.dataset.g!==b.dataset.f&&c.dataset.g!=='compartilhavel'}})}}}});</script>'''
    write("amazon/index.html", h + rodape())
    return n


def main():
    if PREVIA and os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, exist_ok=True)
    if not PREVIA:  # limpa páginas geradas antes (perfume que saiu não fica no ar)
        for d in ["perfume", "perfumes", "ofertas", "selecao", "descubra", "sobre", "privacidade", "termos", "comparar", "favoritos", "amazon"] + [o[1] for o in ORCAMENTOS] + [c[0] for c in CATEGORIAS]:
            if os.path.isdir(os.path.join(OUT, d)):
                shutil.rmtree(os.path.join(OUT, d))
    preparar_assets()
    dados_js()
    if AMZ_PAG:
        print(pg_amazon(), "perfumes na página da Amazon")
    paths = ["", "perfumes/", "ofertas/", "descubra/", "sobre/", "privacidade/", "termos/"] + (["amazon/"] if V4 else [])
    pg_home()
    pg_lista("perfumes/", "Todos os perfumes", "Todos os perfumes",
             "Importados, árabes e nacionais, com o preço conferido, a loja que vende e as notas de cada um. Filtre por família, preço ou ocasião.",
             PERF, "catalogo", "Catálogo", [("perfumes/", "Perfumes")])
    ofs = sorted([p for p in PERF if p["pct"] >= OFERTA_MIN], key=lambda p: -p["pct"])
    pg_lista("ofertas/", "Ofertas de perfumes originais", "Ofertas selecionadas",
             f"Perfumes originais com {OFERTA_MIN}% ou mais de desconto, sem depender de cupom. Preços conferidos em {data_br(ULTIMA)} no Mercado Livre; podem mudar a qualquer momento.",
             ofs, "ofertas", "Ofertas", [("ofertas/", "Ofertas")], ordem="desconto")
    for slug, rot, h1, title, desc, f in CATEGORIAS:
        lista = [p for p in PERF if f(p)]
        if lista:
            g = slug in ("perfumes-arabes", "perfumes-importados", "perfumes-inspirados-em-nicho", "perfumes-nacionais")
            pg_lista(slug + "/", title, h1, desc, lista, "categoria_" + slug, "Categoria", [("perfumes/", "Perfumes"), (slug + "/", h1)], genero=g)
            paths.append(slug + "/")
    for slug, rot, h1, desc, f in SELECOES:
        lista = [p for p in PERF if f(p)]
        if lista:
            pg_lista("selecao/" + slug + "/", h1, h1, desc, lista, "selecao_" + slug, "Seleção especial", [("perfumes/", "Perfumes"), ("selecao/" + slug + "/", h1)])
            paths.append("selecao/" + slug + "/")
    for teto, slug, h1, desc in ORCAMENTOS:
        lista = sorted([p for p in PERF if p["preco"] <= teto], key=lambda p: p["preco"])
        if lista:
            pg_lista(slug + "/", h1, h1, desc, lista, "orcamento_" + str(teto), "Por orçamento", [("perfumes/", "Perfumes"), (slug + "/", h1)], ordem="menor")
            paths.append(slug + "/")
    pares = pares_validos()
    for a, b in pares:
        paths.append(pg_comparar(a, b))
    pg_comparar_hub(pares)
    paths.append("comparar/")
    for p in PERF:
        pg_perfume(p)
        paths.append(f"perfume/{p['slug']}/")
    for p in FORA:
        pg_fora(p)
        paths.append(f"perfume/{p['slug']}/")
    pg_favoritos()
    pg_descubra()
    pg_institucionais()
    if not PREVIA:
        pg_404()
        sitemap(paths)
    print(f"{len(FORA)} indisponíveis com página: {[p['nome'] for p in FORA]}")
    print(f"{len(PERF)} perfumes · {len(ofs)} ofertas · {len(paths)} páginas em {OUT} (base {BASE})")


if __name__ == "__main__":
    main()
