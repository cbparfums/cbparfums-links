# Em teste: só na prévia (/novo/) até o Caio aprovar.
PERFUMES = PERFUMES + [{
    "marca": "Mugler", "nome": "Angel", "img": open(f"{DIR}/angel_b64.txt").read(),
    "tipo": "Eau de Parfum · 25 e 100 ml",
    "frase": "Doce, gourmand e marcante.",
    "notas": "Algodão-doce, frutas vermelhas, mel, patchouli, chocolate, baunilha",
    "ocasiao": "Noite, festas e dias frios",
    "link": "https://meli.la/12dzq6P",
    "links": [("100 ml", "https://meli.la/12dzq6P"), ("25 ml", "https://meli.la/1jaBvJE")],
    "genero": "feminino",
}]
DESIGNERS = list(DESIGNERS) + ["Angel"]
VENDEDOR["Angel"] = ("Mugler", "oficial")
CONFIANCA["Angel"] = ["Nota 4,8 · +5 mil vendidos (100 ml)", "Loja oficial Mugler", "Entrega Full"]
PRINCIPAL_EXTRA.update({"Angel": "gourmand"})
