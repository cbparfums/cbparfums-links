"""Story 1080x1920 do grupo: pega a imagem "Oferta do dia" (1080x1080) e chama para o Clube VIP.
Uso: python3 gerar_story.py oferta.jpg saida.jpg"""
import sys, os
from playwright.sync_api import sync_playwright
src, out = os.path.abspath(sys.argv[1]), sys.argv[2]; tmp = "/tmp/oferta_grupo"; os.makedirs(tmp, exist_ok=True)
html = f'''<html><head><style>
@font-face{{font-family:Lora;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf)}}
@font-face{{font-family:LoraI;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf)}}
body{{margin:0;width:1080px;height:1920px;background:#2f1c15;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.k{{position:absolute;top:262px;width:100%;text-align:center;color:#d8b47a;font-size:26px;letter-spacing:.32em;font-weight:600}}
h1{{position:absolute;top:310px;width:100%;margin:0;text-align:center;color:#f4ece3;font-family:Lora;font-weight:500;font-size:64px;line-height:1.1}}
h1 i{{font-family:LoraI;color:#efc451}}
.of{{position:absolute;top:470px;left:60px;width:960px;height:960px;border-radius:28px;box-shadow:0 30px 70px rgba(0,0,0,.45)}}
.cta{{position:absolute;top:1468px;width:100%;text-align:center;color:#f4ece3;font-size:36px;font-weight:700}}
.cta span{{display:block;margin-top:10px;color:#d8c3a5;font-weight:400;font-size:28px}}
</style></head><body>
<div class="k">CLUBE VIP · C&amp;B PARFUMS</div>
<h1>Oferta de hoje<br><i>no grupo</i></h1>
<img class="of" src="file://{src}">
<div class="cta">Toque no link e entre no Clube VIP<span>Grupo grátis no WhatsApp · ninguém vê seu número</span></div>
</body></html>'''
open(f"{tmp}/s.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(f"file://{tmp}/s.html"); pg.wait_for_timeout(400); pg.screenshot(path=out, type="jpeg", quality=92); b.close()
