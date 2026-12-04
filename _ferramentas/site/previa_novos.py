# Perfumes novos que aparecem SÓ na prévia (/novo/) até o Caio aprovar.
# Ao aprovar: mover os dicionários para PERFUMES em build.py e as anotações para os dicionários de lá.
NOVOS = [
    {
        "marca": "Azzaro",
        "nome": "Azzaro Sport",
        "tipo": "Eau de Toilette · 100 ml",
        "frase": "Fresco, cítrico e aromático.",
        "notas": "Toranja, sálvia, sândalo, fava tonka",
        "ocasiao": "Dia a dia, academia e calor",
        "link": "https://meli.la/2qEEmmK",
        "img": open(f"{DIR}/novo_azzaro_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Calvin Klein",
        "nome": "CK One",
        "tipo": "Eau de Toilette · 200 ml",
        "frase": "Cítrico, limpo e atemporal.",
        "notas": "Bergamota, abacaxi, chá verde, almíscar",
        "ocasiao": "Dia a dia, trabalho e calor",
        "link": "https://meli.la/1QvPSiK",
        "img": open(f"{DIR}/novo_ck_b64.txt").read(),
        "genero": "compartilhavel",
    },
    {
        "marca": "Benetton",
        "nome": "We Are Tribe Intense",
        "tipo": "Eau de Parfum · 90 ml",
        "frase": "Aromático, atalcado e amadeirado.",
        "notas": "Canela, íris, lavanda, couro, vetiver",
        "ocasiao": "Fim de tarde, noite e dias frios",
        "link": "https://meli.la/2jvjrff",
        "img": open(f"{DIR}/novo_tribe_b64.txt").read(),
        "genero": "masculino",
    },
]
PERFUMES = PERFUMES + NOVOS
DESIGNERS = list(DESIGNERS) + ["Azzaro Sport", "CK One", "We Are Tribe Intense"]
VENDEDOR.update({
    "Azzaro Sport": ("Azzaro", "oficial"),
    "CK One": ("Rocha Importados", "oficial"),
    "We Are Tribe Intense": ("Benetton", "oficial"),
})
CONFIANCA.update({
    "Azzaro Sport": ["Nota 4,7 · +10 mil vendidos", "Loja oficial Azzaro", "Envio Full"],
    "CK One": ["Nota 4,7 · +10 mil vendidos", "Loja oficial Rocha Importados", "NF-e verificada (nota fiscal)"],
    "We Are Tribe Intense": ["Nota 4,6 · +100 vendidos", "Loja oficial Benetton", "Envio Full"],
})
PRINCIPAL_EXTRA = {"Azzaro Sport": "aromatico", "CK One": "citrico", "We Are Tribe Intense": "aromatico"}
