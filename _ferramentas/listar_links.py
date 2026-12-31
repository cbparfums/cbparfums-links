"""Lista todos os links de compra do site (inclusive os ocultos) em links.json: [nome, tamanho, url].

Lê a lista PERFUMES final do build.py (a mesma que o site usa), então pega também os perfumes
acrescentados depois de OFERTAS (La Vie Est Belle, Lattafa novos etc.).
"""
import os, re, json
AQUI = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(AQUI, "site", "build.py")
src = open(BUILD).read()
ns = {"__file__": BUILD}
cwd = os.getcwd()
os.chdir(os.path.join(AQUI, "site"))
try:
    exec(compile(src[:src.index("\ncards = []")], "build.py", "exec"), ns)
    if os.path.exists("amazon_novos.py"):  # perfumes que entraram pela Amazon e também têm link no Mercado Livre
        exec(compile(open("amazon_novos.py").read(), "amazon_novos.py", "exec"), ns)
finally:
    os.chdir(cwd)
out, vistos = [], set()
for p in ns["PERFUMES"]:
    for tam, url in (p.get("links") or ([("", p["link"])] if p.get("link") else [])):
        if url not in vistos:
            vistos.add(url)
            out.append([p["nome"], tam, url])
# ocultos (OCULTOS tira da lista PERFUMES): lê direto dos blocos do build.py para conferir se voltaram
for bloco in re.findall(r"\{\s*\"marca\".*?\n\s*\}", src, re.S):
    mn = re.search(r'"nome": "([^"]+)"', bloco)
    if not mn or mn.group(1) not in ns.get("OCULTOS", set()):
        continue
    m = re.search(r'"links": \[(.*?)\]', bloco, re.S)
    pares = re.findall(r'\("([^"]+)", "([^"]+)"\)', m.group(1)) if m else []
    if not pares:
        ml = re.search(r'"link": "([^"]+)"', bloco)
        pares = [("", ml.group(1))] if ml else []
    for tam, url in pares:
        if url not in vistos:
            vistos.add(url)
            out.append([mn.group(1), tam, url])
json.dump(out, open(os.path.join(AQUI, "links.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "links em _ferramentas/links.json")
