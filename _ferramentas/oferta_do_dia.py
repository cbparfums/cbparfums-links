"""Oferta do dia do canal do WhatsApp (modelo aprovado pelo Caio: fundo marrom, moldura dourada, card creme, selo amarelo).

1) Ver as melhores opções de hoje:   python3 _ferramentas/oferta_do_dia.py escolher
2) Gerar imagem e texto:             python3 _ferramentas/oferta_do_dia.py gerar "Nome do perfume" "100 ml" pasta_saida [--por 197 --de 399.9 --conferido-hoje]
   (--por/--de só quando o preço acabou de ser visto no anúncio e mudou; --conferido-hoje quando foi visto agora)

O que já saiu fica em _ferramentas/canal_historico.json, para não repetir perfume em 45 dias.
"""
import argparse, json, os, re, sys, unicodedata
from datetime import date, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
HIST = os.path.join(AQUI, "canal_historico.json")
CAT = json.load(open(os.path.join(RAIZ, "assets", "catalogo.json")))
hist = json.load(open(HIST)) if os.path.exists(HIST) else []
hoje = date.today()
MAIS_PEDIDOS = {"Khamrah", "Yara", "Yara Tous", "Asad", "Asad Bourbon", "Asad Elixir", "Club de Nuit Intense Man", "Liquid Brun", "9pm", "Hawas For Him",
                "Fakhar Black", "Fakhar Rose", "Sabah Al Ward", "Effervescent", "Effervescent Summer", "Good Girl", "La Vie Est Belle", "Invictus Parfum",
                "1 Million", "Le Male", "Stronger With You", "Light Blue", "Idôle", "Acqua di Giò", "Bade'e Al Oud for Glory", "The Kingdom", "Pacific Aura"}
EVITAR = {"Asad Elixir", "Habibi Prince"}  # recusados pelo Caio
EMOJI = {"Gourmand": "🍯", "Cítrico": "🍊", "Aquático": "🌊", "Amadeirado": "🪵", "Oriental": "✨", "Aromático": "🌿", "Floral": "🌸", "Especiado": "🔥"}


def brl(v):
    s = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + (s[:-3] if s.endswith(",00") else s)


def off(por, de):
    return int(100 * (1 - por / de) + 1e-9)  # arredonda para baixo, igual ao selo do Mercado Livre


def opcoes(dias=6):
    recentes = {h["nome"] for h in hist if (hoje - date.fromisoformat(h["data"])).days < 45}
    ultimos = [h for h in hist if (hoje - date.fromisoformat(h["data"])).days < 3]
    out = []
    for p in CAT:
        if p["n"] in recentes | EVITAR:
            continue
        boas = [o for o in p["o"] if o["l"] == "ml" and o.get("d") and off(o["r"], o["d"]) >= 20 and o["s"] == "Loja oficial"
                and (hoje - date.fromisoformat(o["c"])).days <= dias]
        if not boas:
            continue
        o = max(boas, key=lambda o: (o["pc"], -o["r"]))
        nota = o["pc"] + (15 if p["n"] in MAIS_PEDIDOS else 0) + (12 if o["r"] <= 300 else 6 if o["r"] <= 450 else -10 if o["r"] > 700 else 0) 
        if ultimos and ultimos[-1].get("genero") == p["g"]:
            nota -= 14  # alterna masculino e feminino
        if any(h.get("marca") == p["m"] for h in ultimos):
            nota -= 12
        out.append((nota, p, o))
    if not out and dias < 12:
        return opcoes(12)  # sem conferência recente: usa a última, com a data no texto
    return sorted(out, key=lambda x: -x[0])


def gerar(nome, tam, saida, por=None, de=None, conferido_hoje=False):
    p = next(x for x in CAT if x["n"] == nome)
    o = next(x for x in p["o"] if x["l"] == "ml" and (x["t"] == tam or not tam))
    por, de = por or o["r"], de or o["d"]
    pct = off(por, de)
    dia = hoje if conferido_hoje else date.fromisoformat(o["c"])
    from PIL import Image
    import numpy as np
    ns = {}
    exec(open(os.path.join(AQUI, "canal_base.py")).read(), ns)
    os.makedirs(saida, exist_ok=True); ns["OUT"] = saida
    im = Image.open(os.path.join(RAIZ, "assets", "img", p["s"] + ".jpg")).convert("RGB")
    a = np.asarray(im).astype(float); a = np.clip(a * 255.0 / np.maximum(a[2:8, 2:8].mean(axis=(0, 1)), 1), 0, 255)
    ys, xs = np.where((255 - a.min(axis=2)) > 14)
    im = Image.fromarray(a.astype("uint8")).crop((max(xs.min() - 6, 0), max(ys.min() - 6, 0), min(xs.max() + 7, im.width), min(ys.max() + 7, im.height)))
    if im.width / im.height > 1.02:  # frasco largo: completa em cima e embaixo para caber no card
        q = Image.new("RGB", (im.width, int(im.width / 1.02)), "white"); q.paste(im, (0, q.height - im.height)); im = q
    tmp = os.path.join(saida, "_foto.png"); im.save(tmp)
    arq = "oferta_" + hoje.strftime("%d-%m") + "_" + p["s"].replace("-", "_")
    extra = " · ".join(x for x in (p["t"], o["t"]) if x)
    ns["make"](arq, os.path.abspath(tmp), (0, 0, im.width, im.height), p["m"], p["n"], extra, brl(de), brl(por), "Preço de " + dia.strftime("%d/%m"), pct)
    os.remove(tmp)
    fam = p["f"].split(" · ")[0]
    notas = [n.strip().lower() for n in p["nt"].split(",")][:3]
    texto = f"""{EMOJI.get(fam, "✨")} *{p['n']}, da {p['m']}*
{fam}, com {', '.join(notas[:-1])} e {notas[-1]}. Bom para {p['oc'][0].lower() + p['oc'][1:]}.

{o['t'] + ': ' if o['t'] else ''}de {brl(de)} por *{brl(por)}* ({pct}% OFF)
👉 {o['u']}

✅ Loja oficial
{"Preço de hoje, pode mudar." if dia == hoje else "Preço visto em " + dia.strftime('%d/%m') + ", pode mudar."}"""
    open(os.path.join(saida, arq + ".txt"), "w").write(texto)
    hist.append({"data": hoje.isoformat(), "nome": p["n"], "marca": p["m"], "genero": p["g"], "tamanho": o["t"], "por": por, "url": o["u"]})
    json.dump(hist, open(HIST, "w"), ensure_ascii=False, indent=0)
    print(os.path.join(saida, arq + ".png")); print(texto)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="c", required=True)
    sub.add_parser("escolher"); g = sub.add_parser("gerar")
    g.add_argument("nome"); g.add_argument("tamanho"); g.add_argument("saida"); g.add_argument("--por", type=float); g.add_argument("--de", type=float); g.add_argument("--conferido-hoje", action="store_true")
    a = ap.parse_args()
    if a.c == "escolher":
        for n, p, o in opcoes()[:8]:
            print(f"{n:>3} | {p['n']} | {o['t']} | {p['g']} | {brl(o['d'])} por {brl(o['r'])} ({off(o['r'], o['d'])}%) | {o['v']} {o['s']} | visto {o['c']} | {o['u']}")
    else:
        gerar(a.nome, a.tamanho, a.saida, a.por, a.de, a.conferido_hoje)
