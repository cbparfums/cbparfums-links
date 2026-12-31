# Perfumes com oferta só na Amazon (entram no site e na prévia).
IMGFILE_EXTRA = globals().get("IMGFILE_EXTRA", {})
def _p(marca, nome, img, tipo, frase, notas, ocasiao, genero):
    IMGFILE_EXTRA[nome] = img
    return {"marca": marca, "nome": nome, "img": open(f"{DIR}/{img}_b64.txt").read(), "tipo": tipo, "frase": frase,
            "notas": notas, "ocasiao": ocasiao, "links": [], "genero": genero}
_NOVOS = [
    _p("Emporio Armani", "Stronger With You Intensely", "swy_intensely", "Eau de Parfum · 50 ml", "Doce, quente e envolvente.",
       "Pimenta rosa, zimbro, violeta, toffee, canela, lavanda, sálvia, baunilha, âmbar, fava tonka, camurça", "Noite, encontros e dias frios", "masculino"),
    _p("Emporio Armani", "Stronger With You Parfum", "swy_parfum", "Parfum · 50 ml", "Castanha, baunilha e couro.",
       "Pimenta rosa, mandarina, lavanda, canela, sálvia, castanha, baunilha, couro", "Noite, encontros e dias frios", "masculino"),
    _p("Jean Paul Gaultier", "Le Male", "le_male_edt", "Eau de Toilette · 125 ml", "O clássico de lavanda e baunilha.",
       "Lavanda, hortelã, cardamomo, bergamota, canela, flor de laranjeira, baunilha, fava tonka, âmbar, sândalo", "Dia a dia, noite e encontros", "masculino"),
    _p("Armaf", "Club de Nuit Sillage", "cdn_sillage", "Eau de Parfum · 105 ml", "Cítrico, limpo e elegante.",
       "Bergamota, limão, groselha preta, gengibre, rosa, íris, jasmim, ambroxan, almíscar, sândalo, cedro", "Dia a dia, trabalho e calor", "masculino"),
    _p("Versace", "Eros Flame", "eros_flame", "Eau de Parfum · 200 ml", "Cítrico apimentado e quente.",
       "Mandarina, pimenta, limão, alecrim, gerânio, rosa, baunilha, fava tonka, sândalo, cedro, patchouli", "Noite, festas e dias frios", "masculino"),
    _p("Carolina Herrera", "212 Men", "212_men", "Eau de Toilette · 200 ml", "Fresco, verde e versátil.",
       "Toranja, bergamota, lavanda, gengibre, violeta, sálvia, almíscar, sândalo, vetiver, incenso", "Dia a dia, trabalho e calor", "masculino"),
    _p("Azzaro", "Azzaro Pour Homme", "azzaro_ph", "Eau de Toilette · 50 ml", "Fougère clássico e elegante.",
       "Lavanda, limão, manjericão, bergamota, sálvia, anis, vetiver, patchouli, cedro, musgo de carvalho, couro, âmbar, fava tonka", "Dia a dia e trabalho", "masculino"),
    _p("Rabanne", "Invictus Victory", "invictus_victory", "Eau de Parfum Extrême · 100 ml", "Olíbano, lavanda e baunilha.",
       "Pimenta rosa, limão, olíbano, lavanda, baunilha, fava tonka, âmbar", "Noite, festas e baladas", "masculino"),
    _p("Versace", "Eros Eau de Parfum", "eros_edp", "Eau de Parfum · 100 ml", "Doce, fresco e marcante.",
       "Hortelã, maçã, limão, mandarina, ambroxan, gerânio, sálvia, baunilha, cedro, sândalo, patchouli, couro", "Noite, festas e encontros", "masculino"),
    _p("Emporio Armani", "Power of You", "power_of_you", "Eau de Parfum · 90 ml", "Frutado, solar e gourmand.",
       "Maracujá, laranja amarga, limão, jasmim-manga, notas solares, baunilha, benjoim, ládano", "Dia a dia, encontros e calor", "feminino"),
    _p("Lancôme", "La Nuit Trésor", "la_nuit_tresor", "Eau de Parfum · 50 ou 100 ml", "Praliné, rosa e baunilha.",
       "Pera, tangerina, bergamota, morango, rosa, orquídea, maracujá, praliné, caramelo, baunilha, patchouli, incenso, café", "Noite, encontros e dias frios", "feminino"),
    _p("Lancôme", "Idôle", "idole", "Eau de Parfum · 25, 50 ou 100 ml", "Rosa limpa e luminosa.",
       "Pera, bergamota, pimenta rosa, rosa, jasmim, almíscar branco, baunilha, patchouli, cedro", "Dia a dia, trabalho e encontros", "feminino"),
    _p("Calvin Klein", "CK One Essence", "ck_one_essence", "Parfum Intense · 100 ml", "Chá, cítricos e almíscar.",
       "Chá branco, bergamota, laranja sanguínea, pimenta preta, chá verde, hortelã, gerânio, almíscar, sândalo, incenso, musgo", "Dia a dia, trabalho e calor", "masculino"),
]
for _x in _NOVOS:  # 14/12: CK One Essence sai da Amazon (R$ 557) e entra pelo Mercado Livre, loja oficial Bagatelle
    if _x["nome"] == "CK One Essence":
        _x.pop("links", None); _x["link"] = "https://meli.la/1UZww85"
# 30/12/2026: os perfumes que só tinham Amazon ganham o botão do Mercado Livre (loja oficial, preço conferido junto com os outros)
_ML_EXTRA = {
    "Stronger With You Intensely": [("50 ml", "https://meli.la/1RfRiDT")],
    "Stronger With You Parfum": [("50 ml", "https://meli.la/1w6kSTo")],
    "Club de Nuit Sillage": [("105 ml", "https://meli.la/2JQkLSR")],
    "Eros Flame": [("200 ml", "https://meli.la/1DYVJeA")],
    "212 Men": [("200 ml", "https://meli.la/29ywHkV")],
    "Azzaro Pour Homme": [("50 ml", "https://meli.la/33sTNBC"), ("100 ml", "https://meli.la/14uMTbj")],
    "Invictus Victory": [("100 ml", "https://meli.la/14vQYEo")],
    "Eros Eau de Parfum": [("100 ml", "https://meli.la/2G81N3w")],
    "La Nuit Trésor": [("50 ml", "https://meli.la/1oeByuE"), ("100 ml", "https://meli.la/2T2DQKe")],
}
for _x in _NOVOS:
    if _x["nome"] in _ML_EXTRA and not _x.get("links"):
        _x["links"] = list(_ML_EXTRA[_x["nome"]])
VENDEDOR["CK One Essence"] = ("Época Cosméticos", "oficial")
CONFIANCA["CK One Essence"] = ["Loja oficial Época Cosméticos · +50 mil vendas"]
_JA = {p['nome'] for p in PERFUMES}  # 19/12: se já entrou pela loja oficial no ML, a Amazon vira só o 2º botão
_NOVOS = [p for p in _NOVOS if p['nome'] not in _JA]
PERFUMES = list(PERFUMES) + _NOVOS
DESIGNERS = list(DESIGNERS) + [p["nome"] for p in _NOVOS if p["marca"] != "Armaf"]
ARABES = list(ARABES) + ["Club de Nuit Sillage"]
LEMBRA["Club de Nuit Sillage"] = ("Lembra o", "Silver Mountain Water", "Creed")
for _x in _NOVOS:
    GENERO[_x["nome"]] = _x["genero"]
PRINCIPAL_EXTRA = dict(globals().get("PRINCIPAL_EXTRA", {}), **{
    "Stronger With You Intensely": "gourmand", "Stronger With You Parfum": "gourmand", "Le Male": "aromatico",
    "Club de Nuit Sillage": "citrico", "Eros Flame": "especiado", "212 Men": "citrico", "Azzaro Pour Homme": "aromatico",
    "Invictus Victory": "oriental", "Eros Eau de Parfum": "aromatico", "Power of You": "floral", "La Nuit Trésor": "gourmand", "Idôle": "floral", "CK One Essence": "citrico"})

PERFUMES = [p for p in PERFUMES if p["nome"] not in OCULTOS]  # oculta também os perfumes só da Amazon
