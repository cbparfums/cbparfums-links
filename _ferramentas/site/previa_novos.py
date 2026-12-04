# Em teste: só na prévia (/novo/) até o Caio aprovar.
# Lattafa escolhidos pelo Caio em 04/12/2026 (lojas oficiais no ML)
PERFUMES = PERFUMES + [{
    "marca": "Lattafa", "nome": "Fakhar Rose", "img": open(f"{DIR}/fakhar_rose_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Floral branco, cremoso e marcante.",
    "notas": "Frutas, lírio, romã, tuberosa, jasmim, gardênia, rosa, baunilha, sândalo",
    "ocasiao": "Encontros, noite e eventos",
    "link": "https://meli.la/2NVfTuG",
    "genero": "feminino",
}, {
    "marca": "Lattafa", "nome": "Eclaire", "img": open(f"{DIR}/eclaire_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Doce, cremoso e aconchegante.",
    "notas": "Caramelo, leite, açúcar, mel, flores brancas, baunilha, praliné",
    "ocasiao": "Dia a dia, encontros e dias frios",
    "link": "https://meli.la/33pd3XV",
    "genero": "feminino",
}, {
    "marca": "Lattafa", "nome": "Asad", "img": open(f"{DIR}/asad_lattafa_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Especiado, quente e marcante.",
    "notas": "Pimenta-preta, tabaco, abacaxi, patchouli, café, íris, baunilha, âmbar",
    "ocasiao": "Noite, encontros e dias frios",
    "link": "https://meli.la/2ioWsXc",
    "genero": "masculino",
}, {
    "marca": "Lattafa", "nome": "Bade'e Al Oud for Glory", "img": open(f"{DIR}/oud_for_glory_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Amadeirado, defumado e intenso.",
    "notas": "Açafrão, noz-moscada, lavanda, oud, patchouli, almíscar",
    "ocasiao": "Noite, eventos e dias frios",
    "link": "https://meli.la/2jB155o",
    "genero": "masculino",
}, {
    "marca": "Lattafa", "nome": "Qaed Al Fursan", "img": open(f"{DIR}/qaed_al_fursan_b64.txt").read(),
    "tipo": "Eau de Parfum · 90 ml",
    "frase": "Frutado, tropical e amadeirado.",
    "notas": "Abacaxi, açafrão, abeto, jasmim, cedro, âmbar, oud",
    "ocasiao": "Dia a dia, trabalho e calor",
    "link": "https://meli.la/1Em36km",
    "genero": "masculino",
}, {
    "marca": "Lattafa", "nome": "Khamrah Qahwa", "img": open(f"{DIR}/khamrah_qahwa_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Gourmand, especiado e com café.",
    "notas": "Canela, cardamomo, gengibre, praliné, frutas cristalizadas, café, baunilha, fava tonka",
    "ocasiao": "Noite, festas e dias frios",
    "link": "https://meli.la/2Rs6tAT",
    "genero": "masculino",
}]
ARABES = list(ARABES) + ["Fakhar Rose", "Eclaire", "Asad", "Bade'e Al Oud for Glory", "Qaed Al Fursan", "Khamrah Qahwa"]
LEMBRA.update({
    "Fakhar Rose": ("Lembra o", "L'Interdit", "Givenchy"),
    "Eclaire": ("Lembra o", "Bianco Latte", "Giardini di Toscana"),
    "Asad": ("Lembra o", "Sauvage Elixir", "Dior"),
    "Bade'e Al Oud for Glory": ("Lembra o", "Oud for Greatness", "Initio"),
    "Qaed Al Fursan": ("Lembra o", "Aventus", "Creed"),
    "Khamrah Qahwa": ("Lembra o", "Angels’ Share", "Kilian"),
})
VENDEDOR.update({
    "Fakhar Rose": ("Lipx", "oficial"), "Eclaire": ("WATHIQ PARFUMS", "oficial"), "Asad": ("KID'S LIFE", "oficial"),
    "Bade'e Al Oud for Glory": ("Lipx", "oficial"), "Qaed Al Fursan": ("Lipx", "oficial"), "Khamrah Qahwa": ("Lipx", "oficial"),
})
CONFIANCA.update({
    "Fakhar Rose": ["+1.000 vendidos", "Loja oficial Lipx", "NF-e verificada (nota fiscal)"],
    "Eclaire": ["+10 mil vendidos", "Loja oficial Wathiq Parfums", "NF-e verificada (nota fiscal)"],
    "Asad": ["+10 mil vendidos", "Loja oficial Kid's Life", "NF-e verificada (nota fiscal)"],
    "Bade'e Al Oud for Glory": ["+1.000 vendidos", "Loja oficial Lipx", "NF-e verificada (nota fiscal)"],
    "Qaed Al Fursan": ["+5 mil vendidos", "Loja oficial Lipx", "NF-e verificada (nota fiscal)"],
    "Khamrah Qahwa": ["+1.000 vendidos", "Loja oficial Lipx", "NF-e verificada (nota fiscal)"],
})
PRINCIPAL_EXTRA.update({"Fakhar Rose": "floral", "Eclaire": "gourmand", "Asad": "especiado",
                        "Bade'e Al Oud for Glory": "amadeirado", "Qaed Al Fursan": "amadeirado", "Khamrah Qahwa": "gourmand"})
OFERTAS.update({"Fakhar Rose": 39, "Eclaire": 24, "Asad": 26, "Bade'e Al Oud for Glory": 37, "Qaed Al Fursan": 33, "Khamrah Qahwa": 22})
