"""Atualiza o site publicado.

- Se existir _ferramentas/novo_site/NO_AR: o site novo está no ar -> roda novo_site/gerar.py (raiz).
- Senão: gera o site antigo (site/build.py -> index.html) e, se a prévia /novo/ existir, atualiza a prévia.
Uso: python3 _ferramentas/atualizar_site.py
"""
import os, runpy, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(AQUI)
GERAR = os.path.join(AQUI, "novo_site", "gerar.py")

GERAR_V2 = os.path.join(AQUI, "novo_site_v2", "gerar.py")  # versão aguardando aprovação (prévia em /novo/)

if os.path.exists(os.path.join(AQUI, "novo_site", "NO_AR")):
    subprocess.run([sys.executable, GERAR], check=True)
    if os.path.exists(GERAR_V2):
        subprocess.run([sys.executable, GERAR_V2, "--previa"], check=True)
    sys.exit(0)

runpy.run_path(os.path.join(AQUI, "site", "build.py"))
b = open(os.path.join(AQUI, "site", "cb_links.html")).read()
pre = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>*,*::before,*::after{box-sizing:border-box}body{margin:0;-webkit-text-size-adjust:100%}img{max-width:100%;display:block}[hidden]{display:none!important}</style>
"""
assert b.count("</style>") == 1
i = b.index("</style>\n") + len("</style>\n")
out = pre + b[:i] + "</head>\n<body>\n" + b[i:].rstrip("\n") + "\n</body>\n</html>\n"
open(os.path.join(REPO, "index.html"), "w").write(out)
os.remove(os.path.join(AQUI, "site", "cb_links.html"))
print("index.html (site atual) atualizado")
if os.path.isdir(os.path.join(REPO, "novo")):
    subprocess.run([sys.executable, GERAR, "--previa"], check=True)
