"""Registra uma conferência de preços do Mercado Livre.

Uso: python3 _ferramentas/registrar_precos.py brutos.json [AAAA-MM-DDTHH:MM]

brutos.json = {"https://meli.la/xxxx": "texto extraído pelo JS do LEIA-ME", ...}
Atualiza site/precos.json (preço atual de cada link) e acrescenta em site/historico.json.
Imprime um resumo: links com problema e maiores descontos.
"""
import json, os, re, sys
from datetime import datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
PRECOS = os.path.join(AQUI, "site", "precos.json")
HIST = os.path.join(AQUI, "site", "historico.json")

NUM = r"([\d.]+)(?: , (\d{2}))?"


def valor(inteiro, cent):
    return round(float(inteiro.replace(".", "")) + (int(cent) / 100 if cent else 0), 2)


def brl(v):
    s = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s[:-3] if s.endswith(",00") else s


def parse(texto):
    t = re.sub(r"\s+", " ", texto or "").strip()
    if not t or "Minhas listas" in t or "Ir para a lista" in t:
        return {"status": "quebrado"}
    if "Anúncio pausado" in t or "Anuncio pausado" in t:
        return {"status": "pausado"}
    principal = t.split("Outra opção de compra")[0]
    e = {"status": "ok"}
    m = re.search(r" Por (.+?) R\$", principal)
    if m:
        e["vendedor"] = m.group(1).strip()
    precos = [(m.start(), valor(m.group(1), m.group(2))) for m in re.finditer(r"R\$ " + NUM, principal)]
    obs = []
    # "ou R$ X em outros meios" ou "ou R$ X em 10x R$ Y sem juros": X é o preço fora do Pix
    pix = re.search(r"OFF no Pix(?: ou Saldo no Mercado Pago)? ou R\$ " + NUM + r" em (?:outros meios|\d+x)", principal)
    off = re.search(r"(\d+)% OFF( com Cupom)?", principal)
    parc = re.search(r"(\d+)x R\$ " + NUM + r"( sem juros)?", principal)
    parc_pos = parc.start() if parc else 10**9
    # preços antes das parcelas são de/por; os que vêm depois são variações (cupom, outros meios)
    antes = [v for pos, v in precos if pos < parc_pos and not (pix and pos >= pix.start())]
    if pix:
        e["de"] = antes[0]
        e["por"] = valor(pix.group(1), pix.group(2))
        obs.append(f"R$ {brl(antes[1])} no Pix")
    elif off and off.start() < parc_pos and len(antes) >= 2:
        e["de"], e["por"] = antes[0], antes[1]
        if off.group(2):
            e["condicional"] = True
            obs.append("Preço com cupom")
    elif antes:
        e["por"] = antes[0]
    else:
        return {"status": "sem_preco", "bruto": t[:200]}
    if parc:
        e["parcelas"] = f"{parc.group(1)}x R$ {brl(valor(parc.group(2), parc.group(3)))}" + (" sem juros" if parc.group(4) else "")
        depois = principal[parc.end():]
        mc = re.search(r"R\$ " + NUM + r" com Cupom", depois)
        if mc:
            obs.append(f"R$ {brl(valor(mc.group(1), mc.group(2)))} com cupom")
        mp = re.search(r"(\d+)% OFF com Cupom", depois)
        if mp:
            obs.append(f"+{mp.group(1)}% OFF com cupom")
    mu = re.search(r"ÚLTIMAS (\d+)", t)
    if mu:
        obs.append(f"Últimas {mu.group(1)} unidades")
    outra = t.split("Outra opção de compra")[1] if "Outra opção de compra" in t else ""
    if outra:
        mo = re.findall(r"R\$ " + NUM, outra)
        if mo:
            v = valor(*mo[1]) if len(mo) > 1 and "% OFF" in outra else valor(*mo[0])
            mv = re.search(r"Por (.+?) \d\.\d|Por (.+?)$", outra)
            quem = (mv.group(1) or mv.group(2)).strip() if mv else ""
            obs.append(f"Outra opção: R$ {brl(v)}" + (f" ({quem})" if quem and len(quem) < 30 else ""))
    if obs:
        e["obs"] = " · ".join(obs)
    return e


def main():
    brutos = json.load(open(sys.argv[1]))
    quando = sys.argv[2] if len(sys.argv) > 2 else datetime.now().strftime("%Y-%m-%dT%H:%M")
    precos = json.load(open(PRECOS)) if os.path.exists(PRECOS) else {}
    hist = json.load(open(HIST)) if os.path.exists(HIST) else []
    links = {u: (n, t) for n, t, u in json.load(open(os.path.join(AQUI, "links.json")))}
    problemas = []
    for url, texto in brutos.items():
        e = parse(texto)
        nome, tam = links.get(url, (precos.get(url, {}).get("nome", "?"), precos.get(url, {}).get("tamanho", "")))
        e.update({"nome": nome, "tamanho": tam, "conferido": quando})
        if e["status"] != "ok":
            problemas.append(f"{nome} {tam}: {e['status']} ({url})")
        precos[url] = e
        hist.append({"data": quando[:10], "url": url, "por": e.get("por"), "de": e.get("de"), "status": e["status"], **({"cond": True} if e.get("condicional") else {})})
    json.dump(precos, open(PRECOS, "w"), ensure_ascii=False, indent=1)
    json.dump(hist, open(HIST, "w"), ensure_ascii=False, indent=0)
    print(f"{len(brutos)} links registrados em {quando}")
    for p in problemas:
        print("PROBLEMA:", p)
    ofs = sorted(((round(100 * (1 - e["por"] / e["de"])), e["nome"], e["tamanho"], e["por"]) for e in precos.values()
                  if e["status"] == "ok" and e.get("de") and not e.get("condicional")), reverse=True)
    print("Maiores descontos:")
    for pct, n, t, por in ofs[:12]:
        print(f"  {pct}%  {n} {t}  R$ {brl(por)}")


if __name__ == "__main__":
    main()
