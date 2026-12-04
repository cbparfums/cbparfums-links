# Em teste: só na prévia (/novo/) até o Caio aprovar.
PERFUMES = PERFUMES + [{
    "marca": "Rayhaan", "nome": "Pacific Aura", "img": open(f"{DIR}/pacific_aura_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Cítrico, fresco e frutado.",
    "notas": "Bergamota, menta, groselha preta, manjericão, figo, âmbar",
    "ocasiao": "Dia a dia, trabalho e calor",
    "link": "https://meli.la/2sPssnn",
    "genero": "masculino",
}]
ARABES = list(ARABES) + ["Pacific Aura"]
LEMBRA["Pacific Aura"] = ("Lembra o", "Pacific Chill", "Louis Vuitton")
VENDEDOR["Pacific Aura"] = ("Lipx", "oficial")
CONFIANCA["Pacific Aura"] = ["Nota 4,8 · +500 vendidos", "Loja oficial Lipx · +250 mil vendas", "NF-e verificada (nota fiscal)"]
PRINCIPAL_EXTRA.update({"Pacific Aura": "citrico"})
