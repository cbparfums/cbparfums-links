# Perfumes em teste: só entram na prévia (/novo/) até o Caio aprovar.
# Fotos: endereço direto do Mercado Livre (IMGURL), sem cópia local.
ML = "https://http2.mlstatic.com/"
NOVOS = [
    {"marca": "Maison Alhambra", "nome": "Salvo Intense", "tipo": "Eau de Parfum · 100 ml",
     "frase": "Fresco, apimentado e marcante.", "notas": "Bergamota, lavanda, pimenta, ambroxan, baunilha",
     "ocasiao": "Dia a dia, trabalho e noite", "link": "https://meli.la/1bVtYBN", "genero": "masculino"},
    {"marca": "Lattafa", "nome": "The Kingdom", "tipo": "Eau de Parfum · 100 ml",
     "frase": "Doce, aromático e envolvente.", "notas": "Lavanda, menta, tabaco, baunilha, fava tonka",
     "ocasiao": "Noite, encontros e dias frios", "link": "https://meli.la/2Lpz6Ad", "genero": "masculino"},
    {"marca": "Lattafa", "nome": "Asad Elixir", "tipo": "Eau de Parfum · 100 ml",
     "frase": "Quente, esfumaçado e intenso.", "notas": "Pimenta rosa, açafrão, tabaco, cedro, baunilha, olíbano",
     "ocasiao": "Noite, eventos e dias frios", "link": "https://meli.la/23Z2SFc", "genero": "masculino"},
    {"marca": "Al Wataniah", "nome": "Sabah Al Ward", "tipo": "Eau de Parfum · 100 ml",
     "frase": "Floral, doce e achocolatado.", "notas": "Tangerina, flor de laranjeira, cacau, jasmim, baunilha, fava tonka",
     "ocasiao": "Noite, encontros e dias frios", "link": "https://meli.la/2hfFq53", "genero": "feminino"},
    {"marca": "Al Wataniah", "nome": "Attar Al Wesal", "tipo": "Eau de Parfum · 100 ml",
     "frase": "Doce, fresco e apimentado.", "notas": "Lavanda, pera, menta, canela, baunilha, cedro",
     "ocasiao": "Dia a dia, noite e encontros", "link": "https://meli.la/2ku6eGG", "genero": "masculino"},
    {"marca": "Al Wataniah", "nome": "Bareeq Al Dhahab", "tipo": "Eau de Parfum · 100 ml",
     "frase": "Quente, ambarado e luxuoso.", "notas": "Rosa, açafrão, pimenta, incenso, âmbar, almíscar",
     "ocasiao": "Noite, eventos e dias frios", "link": "https://meli.la/1RZ8RTf", "genero": "masculino"},
    {"marca": "Afnan", "nome": "Turathi Blue", "tipo": "Eau de Parfum · 90 ml",
     "frase": "Cítrico, fresco e magnético.", "notas": "Toranja, bergamota, tangerina, âmbar, madeiras, almíscar",
     "ocasiao": "Dia a dia, trabalho e calor", "link": "https://meli.la/12soRzw", "genero": "masculino"},
]
IMGURL = {
    "Salvo Intense": ML + "D_NQ_NP_622630-MLA118872271335_102026-O.webp",
    "The Kingdom": ML + "D_NQ_NP_902829-MLA118703466941_102026-O.webp",
    "Asad Elixir": ML + "D_NQ_NP_949443-MLA117938891922_102026-O.webp",
    "Sabah Al Ward": ML + "D_NQ_NP_718533-MLA120742159426_112026-O.webp",
    "Attar Al Wesal": ML + "D_NQ_NP_974011-MLB119302674737_102026-O-perfume-masculino-al-wataniah-attar-al-wesal-100ml-original.webp",
    "Bareeq Al Dhahab": ML + "D_NQ_NP_885753-MLB117707696332_102026-O-perfume-arabe-al-wataniah-bareeq-al-dhahab-100ml-eau-de-parf.webp",
    "Turathi Blue": ML + "D_NQ_NP_747112-MLA118591165179_102026-O.webp",
}
for _p in NOVOS:
    _p["img"] = ""
PERFUMES = PERFUMES + NOVOS
ARABES = list(ARABES) + [p["nome"] for p in NOVOS]
LEMBRA.update({
    "Salvo Intense": ("Lembra o", "Sauvage", "Dior"),
    "The Kingdom": ("Lembra o", "Le Male Elixir", "Jean Paul Gaultier"),
    "Attar Al Wesal": ("Lembra o", "Ultra Male", "Jean Paul Gaultier"),
    "Turathi Blue": ("Lembra o", "Tygar", "Bvlgari"),
})
_LIPX = ["Salvo Intense", "The Kingdom", "Asad Elixir", "Sabah Al Ward", "Attar Al Wesal", "Bareeq Al Dhahab"]
VENDEDOR.update({n: ("Lipx", "oficial") for n in _LIPX})
VENDEDOR["Turathi Blue"] = ("Sieno", "lider")
_NF = "NF-e verificada (nota fiscal)"
CONFIANCA.update({
    "Salvo Intense": ["Nota 4,7 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "The Kingdom": ["Nota 4,9 · +5 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Asad Elixir": ["Nota 4,8 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Sabah Al Ward": ["Nota 4,6 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Attar Al Wesal": ["Nota 4,8 · +10 mil vendidos", "Loja oficial Lipx · +10 mil vendas", _NF],
    "Bareeq Al Dhahab": ["Nota 4,7 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Turathi Blue": ["Nota 4,8 · +5 mil vendidos", "MercadoLíder Sieno · +750 mil vendas", _NF],
})
PRINCIPAL_EXTRA = {
    "Salvo Intense": "aromatico", "The Kingdom": "aromatico", "Asad Elixir": "especiado",
    "Sabah Al Ward": "floral", "Attar Al Wesal": "aromatico", "Bareeq Al Dhahab": "oriental",
    "Turathi Blue": "citrico",
}
