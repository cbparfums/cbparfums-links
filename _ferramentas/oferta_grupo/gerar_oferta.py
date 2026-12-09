"""Imagem padrão da promoção do grupo (Clube VIP) — modelo "Oferta do dia" (1080x1080).
Uso: python3 gerar_oferta.py dados.json saida.jpg
dados.json: {"foto": "caminho.png", "marca": "RABANNE", "nome": "...", "linha": "Eau de Toilette · Loja oficial Rabanne",
             "de": "R$ 769", "por": "R$ 581,83", "pct": 24, "rodape": "100 ml · 12x de R$ 56,26"}
"""
import json, sys, os
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright

d = json.load(open(sys.argv[1])); out = sys.argv[2]; tmp = "/tmp/oferta_grupo"; os.makedirs(tmp, exist_ok=True)
im = Image.open(d["foto"]).convert("RGB"); a = np.asarray(im).astype(int)
ys, xs = np.where((255 - a.min(axis=2)) > 12)
im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)).save(f"{tmp}/b.png")
html = f'''<html><head><style>
@font-face{{font-family:Lora;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf)}}
@font-face{{font-family:LoraI;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf)}}
body{{margin:0;width:1080px;height:1080px;background:#2f1c15;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.moldura{{position:absolute;inset:30px;border:2px solid #b8925a}}
.topo{{position:absolute;top:72px;width:100%;text-align:center;color:#d8b47a;font-size:22px;letter-spacing:.32em;font-weight:600}}
.card{{position:absolute;top:122px;left:50%;transform:translateX(-50%);width:478px;height:466px;background:#f4ece3;border-radius:34px;display:flex;align-items:center;justify-content:center}}
.card img{{height:410px;width:auto;max-width:430px;object-fit:contain;mix-blend-mode:multiply}}
.selo{{position:absolute;top:122px;left:calc(50% + 168px);width:170px;height:170px;border-radius:50%;background:#efc451;box-shadow:inset 0 0 0 5px #d9a92f;
  display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);color:#2f1c15;font-weight:800}}
.selo b{{font-size:52px;line-height:1}} .selo span{{font-size:22px;letter-spacing:.2em}}
.marca{{position:absolute;top:628px;width:100%;text-align:center;color:#d8b47a;font-size:22px;letter-spacing:.3em;font-weight:600}}
h1{{position:absolute;top:660px;width:100%;margin:0;text-align:center;color:#f4ece3;font-family:Lora;font-weight:500;font-size:68px}}
.linha{{position:absolute;top:762px;width:100%;text-align:center;color:#d8c3a5;font-family:LoraI;font-size:32px}}
.de{{position:absolute;top:822px;width:100%;text-align:center;color:#c9b8a3;font-size:30px}} .de s{{color:#c9b8a3}}
.por{{position:absolute;top:858px;width:100%;text-align:center;color:#efc451;font-weight:800;font-size:96px}}
.por i{{font-family:LoraI;font-weight:400;font-size:44px;color:#f4ece3;margin-right:14px}}
.rod{{position:absolute;top:988px;width:100%;text-align:center;color:#d8c3a5;font-size:24px}}
</style></head><body><div class="moldura"></div>
<div class="topo">{d.get("topo", "OFERTA DO DIA")} &nbsp;·&nbsp; C&amp;B PARFUMS</div>
<div class="card"><img src="{tmp}/b.png"></div>
<div class="selo"><b>-{d["pct"]}%</b><span>OFF</span></div>
<div class="marca">{d["marca"]}</div><h1>{d["nome"]}</h1><div class="linha">{d["linha"]}</div>
<div class="de">de <s>{d["de"]}</s></div><div class="por"><i>por</i>{d["por"]}</div>
<div class="rod">{d["rodape"]}</div></body></html>'''
open(f"{tmp}/p.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 1080, "height": 1080})
    pg.goto(f"file://{tmp}/p.html"); pg.wait_for_timeout(400); pg.screenshot(path=out, type="jpeg", quality=92); b.close()
