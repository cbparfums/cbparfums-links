"""Gera o site a partir de site/build.py e grava ../index.html (o que o GitHub Pages publica).
Uso: python3 _ferramentas/atualizar_site.py"""
import os, runpy
AQUI = os.path.dirname(os.path.abspath(__file__))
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
open(os.path.join(AQUI, "..", "index.html"), "w").write(out)
os.remove(os.path.join(AQUI, "site", "cb_links.html"))
print("index.html atualizado")
