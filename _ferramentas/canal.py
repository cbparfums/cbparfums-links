"""Gera imagens 1080x1080 de oferta para o canal do WhatsApp, no estilo C&B.
Uso: python3 _ferramentas/canal.py ofertas.json pasta_saida
ofertas.json = lista de objetos:
 {"arquivo":"01_wanted","nome_site":"Wanted","marca":"Azzaro","nome":"Wanted",
  "extra":"Eau de Toilette · 50 ml","de":"R$ 639","por":"R$ 362,53",
  "quando":"+5% OFF com cupom · 7x sem juros","pct":43}
"nome_site" é o "nome" do perfume em site/build.py: a foto vem da miniatura do site.
Opcional: "foto":"club_elite_b64.txt" quando o perfume foi criado por _a()/_m() e não é achado pelo nome."""
import os, re, sys, json, base64, io
AQUI = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(AQUI, "canal_base.py")).read())
s = open(os.path.join(AQUI, "site", "build.py")).read()
FOTO = dict(re.findall(r'"nome": "([^"]+)",.*?"img": open\(f"\{DIR\}/([a-z0-9_]+_b64\.txt)"\)', s, re.S))
ofertas, saida = json.load(open(sys.argv[1])), sys.argv[2]
os.makedirs(saida, exist_ok=True)
OUT = saida
for o in ofertas:
    arq = o.get("foto") or FOTO.get(o["nome_site"])  # "foto": arquivo _b64.txt, para perfumes criados por _a()/_m()
    b64 = open(os.path.join(AQUI, "site", arq)).read().split(",")[-1]
    tmp = os.path.join(saida, "_foto.png")
    im = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB")
    import numpy as np
    a = np.asarray(im).astype(float); bg = np.maximum(a[2, 2], 1)
    if bg.min() > 200:  # fundo claro: clareia até o branco sem comer o vidro do frasco
        a = np.clip(a * 255.0 / bg, 0, 255); k = a.min(axis=2, keepdims=True)
        a = a + (255 - a) * np.clip((k - 244) / 6, 0, 1)
    im = Image.fromarray(a.astype("uint8"))
    im.save(tmp)
    make(o["arquivo"], tmp, (0, 0, im.width, im.height), o["marca"], o["nome"], o["extra"], o["de"], o["por"], o["quando"], o["pct"])
os.remove(os.path.join(saida, "_foto.png"))
print(len(ofertas), "imagens em", saida)
