"""Lista todos os links de compra do site (inclusive os ocultos) em links.json: [nome, tamanho, url]."""
import os, re, json
AQUI = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(AQUI, "site", "build.py")).read()
s = s[:s.index("\nOFERTAS")] if "\nOFERTAS" in s else s
out = []
for bloco in re.findall(r"\{\s*\"marca\".*?\n    \}", s, re.S):
    nome = re.search(r'"nome": "([^"]+)"', bloco).group(1)
    m = re.search(r'"links": \[(.*?)\]', bloco)
    if m:
        for tam, url in re.findall(r'\("([^"]+)", "([^"]+)"\)', m.group(1)):
            out.append([nome, tam, url])
    else:
        out.append([nome, "", re.search(r'"link": "([^"]+)"', bloco).group(1)])
json.dump(out, open(os.path.join(AQUI, "links.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "links em _ferramentas/links.json")
