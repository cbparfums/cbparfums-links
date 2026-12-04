# Em teste: só na prévia (/novo/) até o Caio aprovar.
PERFUMES = PERFUMES + [{
    "marca": "Lancôme", "nome": "La Vie Est Belle", "img": open(f"{DIR}/la_vie_est_belle_b64.txt").read(),
    "tipo": "Eau de Parfum · 30 a 150 ml",
    "frase": "Doce, elegante e marcante.",
    "notas": "Íris, pralinê, baunilha, patchouli, pera, groselha preta",
    "ocasiao": "Noite, encontros e dias frios",
    "link": "https://meli.la/1maVSZF",
    "links": [("100 ml", "https://meli.la/1maVSZF"), ("50 ml", "https://meli.la/1GDqh3H"),
              ("30 ml", "https://meli.la/2sSJJGD"), ("150 ml", "https://meli.la/1SckMmz")],
    "genero": "feminino",
}, {
    "marca": "Giorgio Armani", "nome": "Acqua di Giò", "img": open(f"{DIR}/acqua_di_gio_b64.txt").read(),
    "tipo": "Eau de Toilette · 50 a 200 ml",
    "frase": "Fresco, aquático e clássico.",
    "notas": "Notas marinhas, bergamota, jasmim, alecrim, cedro, patchouli",
    "ocasiao": "Dia a dia, trabalho e calor",
    "link": "https://meli.la/14PxnK3",
    "links": [("100 ml", "https://meli.la/14PxnK3"), ("200 ml", "https://meli.la/2Nv7wKU"),
              ("50 ml", "https://meli.la/2zo7buK")],
    "genero": "masculino",
}, {
    "marca": "Carolina Herrera", "nome": "212 VIP Rosé", "img": open(f"{DIR}/vip_rose_b64.txt").read(),
    "tipo": "Eau de Parfum · 50 e 80 ml",
    "frase": "Floral, frutado e festivo.",
    "notas": "Champanhe rosé, pimenta rosa, flor de pêssego, almíscar, madeiras",
    "ocasiao": "Festas, saídas e dia a dia",
    "link": "https://meli.la/2kKKL9H",
    "links": [("80 ml", "https://meli.la/2kKKL9H"), ("50 ml", "https://meli.la/1novcjV")],
    "genero": "feminino",
}]
DESIGNERS = list(DESIGNERS) + ["La Vie Est Belle", "Acqua di Giò", "212 VIP Rosé"]
VENDEDOR["La Vie Est Belle"] = ("Lancôme", "oficial")
VENDEDOR["Acqua di Giò"] = ("Armani Beauty", "oficial")
VENDEDOR["212 VIP Rosé"] = ("Carolina Herrera", "oficial")
CONFIANCA["La Vie Est Belle"] = ["Nota 4,8 · +50 mil vendidos", "Loja oficial Lancôme", "Entrega Full"]
CONFIANCA["Acqua di Giò"] = ["Lojas oficiais Armani Beauty e Auma", "NF-e verificada (nota fiscal)", "Entrega Full"]
CONFIANCA["212 VIP Rosé"] = ["+5 mil vendidos", "Loja oficial Carolina Herrera", "Entrega Full"]
PRINCIPAL_EXTRA.update({"La Vie Est Belle": "gourmand", "Acqua di Giò": "aquatico", "212 VIP Rosé": "floral"})
OFERTAS.update({"La Vie Est Belle": 41, "Acqua di Giò": 41, "212 VIP Rosé": 43})
