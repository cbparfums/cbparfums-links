import os
DIR = os.path.dirname(os.path.abspath(__file__))

PERFUMES = [
    {
        "marca": "Lattafa",
        "nome": "Asad Bourbon",
        "tipo": "Eau de Parfum",
        "frase": "Doce, quente e envolvente.",
        "notas": "Ameixa, cacau, baunilha bourbon",
        "ocasiao": "Festas, noite e dias frios",
        "link": "https://meli.la/2BQVCt9",
        "img": open(f"{DIR}/asad_b64.txt").read(),
    },
    {
        "marca": "French Avenue",
        "nome": "Liquid Brun",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Doce, quente e especiado.",
        "notas": "Canela, baunilha bourbon, praliné",
        "ocasiao": "Noite e dias frios",
        "link": "https://meli.la/2wV5nw8",
        "img": open(f"{DIR}/liquid_brun_b64.txt").read(),
    },
    {
        "marca": "Emporio Armani",
        "nome": "Stronger With You",
        "tipo": "Eau de Toilette · 100 ou 50 ml",
        "frase": "Quente, adocicado e especiado.",
        "notas": "Castanha glaçada, lavanda, sálvia",
        "ocasiao": "Noite e dias frios",
        "link": "https://meli.la/2qj99zA",
        "links": [("100 ml", "https://meli.la/2qj99zA"), ("50 ml", "https://meli.la/2zd1gQf")],
        "img": open(f"{DIR}/stronger_b64.txt").read(),
    },
    {
        "marca": "Lab 8 Niche",
        "nome": "Effervescent",
        "tipo": "Deo Parfum · 100 ml",
        "frase": "Cítrico, vibrante e borbulhante.",
        "notas": "Toranja, gengibre, almíscar",
        "ocasiao": "Dia a dia, trabalho e verão",
        "link": "https://meli.la/1XUxfDQ",
        "img": open(f"{DIR}/effervescent_b64.txt").read(),
    },
    {
        "marca": "Afnan",
        "nome": "Supremacy Collector's Edition",
        "tipo": "Eau de Parfum",
        "frase": "Frutado, fresco e amadeirado.",
        "notas": "Abacaxi, bétula, musgo de carvalho",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/1BZvRi8",
        "img": open(f"{DIR}/supremacy_b64.txt").read(),
    },
    {
        "marca": "Bidaya Parfums",
        "nome": "Elliur",
        "tipo": "Eau de Parfum",
        "frase": "Fresco, frutado e aromático.",
        "notas": "Groselha preta, damasco, figo",
        "ocasiao": "Dia a dia, trabalho e calor",
        "link": "https://meli.la/28pGNbM",
        "img": open(f"{DIR}/elliur_b64.txt").read(),
    },
    {
        "marca": "Jean Paul Gaultier",
        "nome": "Le Male Le Parfum",
        "tipo": "Eau de Parfum Intense · 75, 125 ou 200 ml",
        "frase": "Amadeirado, oriental e intenso.",
        "notas": "Cardamomo, lavanda, íris, baunilha",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/1FZYGXk",
        "links": [("200 ml", "https://meli.la/2ynfFhi"), ("125 ml", "https://meli.la/1FZYGXk"), ("75 ml", "https://meli.la/2xiiG2u")],
        "img": open(f"{DIR}/lemale_b64.txt").read(),
    },
        {
        "marca": "Yves Saint Laurent",
        "nome": "Libre",
        "tipo": "Eau de Parfum · 90 ml",
        "frase": "Floral, quente e sensual.",
        "notas": "Lavanda, flor de laranjeira, baunilha",
        "ocasiao": "Dia e noite, encontros e eventos",
        "link": "https://meli.la/1YzqM68",
        "img": open(f"{DIR}/libre_b64.txt").read(),
    },
    {
        "marca": "Yves Saint Laurent",
        "nome": "MYSLF",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Floral, amadeirado e moderno.",
        "notas": "Bergamota, flor de laranjeira, patchouli",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/112vs4T",
        "img": open(f"{DIR}/myslf_b64.txt").read(),
    },
    {
        "marca": "Granado",
        "nome": "Bossa",
        "tipo": "Eau de Toilette · 100 ml",
        "frase": "Cítrico, solar e floral.",
        "notas": "Limão, leite de coco, almíscar",
        "ocasiao": "Dia a dia, praia e verão",
        "link": "https://meli.la/2iioMip",
        "img": open(f"{DIR}/bossa_b64.txt").read(),
    },
    {
        "marca": "Bidaya Parfums",
        "nome": "Maktub La Vie",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Tropical, especiado e envolvente.",
        "notas": "Manga, gengibre, âmbar",
        "ocasiao": "Dia a dia, verão e passeios",
        "link": "https://meli.la/18uT8b2",
        "img": open(f"{DIR}/maktub_b64.txt").read(),
    },
    {
        "marca": "O Boticário",
        "nome": "Floratta Red Passion",
        "tipo": "Eau de Parfum · 75 ml",
        "frase": "Floral, frutado e intenso.",
        "notas": "Maçã, buquê floral, âmbar",
        "ocasiao": "Noite, encontros e festas",
        "link": "https://meli.la/2LFtvyi",
        "img": open(f"{DIR}/floratta_b64.txt").read(),
    },
    {
        "marca": "Lattafa",
        "nome": "Yara",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Doce, cremoso e atalcado.",
        "notas": "Orquídea, heliotrópio, tangerina, frutas tropicais, baunilha, almíscar, sândalo",
        "ocasiao": "Dia a dia, primavera e verão",
        "link": "https://meli.la/2CJHrJ3",
        "img": open(f"{DIR}/yara_b64.txt").read(),
        "genero": "feminino",
    },
    {
        "marca": "O Boticário",
        "nome": "Egeo Vanilla Ubesession",
        "tipo": "Desodorante Colônia · 90 ml",
        "frase": "Doce, cremoso e diferente.",
        "notas": "Pera, ube, matchá, baunilha",
        "ocasiao": "Dia a dia, passeios e baladas",
        "link": "https://meli.la/1LciB19",
        "img": open(f"{DIR}/egeo_b64.txt").read(),
        "genero": "compartilhavel",
    },
    {
        "marca": "Jean Paul Gaultier",
        "nome": "Le Beau",
        "tipo": "Eau de Toilette · 125 ml",
        "frase": "Amadeirado, fresco e adocicado.",
        "notas": "Bergamota, madeira de coco, fava tonka",
        "ocasiao": "Dia a dia, verão e encontros",
        "link": "https://meli.la/2UNDQRi",
        "img": open(f"{DIR}/lebeau_b64.txt").read(),
        "genero": "masculino",
    },
        {
        "marca": "Rabanne",
        "nome": "Phantom",
        "tipo": "Eau de Toilette · 150 ou 50 ml",
        "frase": "Cítrico, aromático e cremoso.",
        "notas": "Limão, lavanda, baunilha",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/2Xdgp97",
        "links": [("150 ml", "https://meli.la/2Xdgp97"), ("50 ml", "https://meli.la/2GqHAjk")],
        "img": open(f"{DIR}/phantom_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "O Boticário",
        "nome": "The Blend Bourbon",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Quente, especiado e intenso.",
        "notas": "Canela, cravo, baunilha, sândalo",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/2qTUTto",
        "img": open(f"{DIR}/blend_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Bidaya Parfums",
        "nome": "Habibi King",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Doce, quente e especiado.",
        "notas": "Canela, baunilha bourbon, praliné",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/31us5dr",
        "img": open(f"{DIR}/habibi_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Carolina Herrera",
        "nome": "Good Girl",
        "tipo": "Eau de Parfum · 30 a 150 ml",
        "frase": "Floral, doce e misterioso.",
        "notas": "Amêndoa, tuberosa, jasmim, cacau",
        "ocasiao": "Noite, encontros e festas",
        "link": "https://meli.la/11cyWYE",
        "links": [("150 ml", "https://meli.la/11cyWYE"), ("80 ml", "https://meli.la/2fPec3X"), ("50 ml", "https://meli.la/1YYc1J4"), ("30 ml", "https://meli.la/2iEeadT")],
        "img": open(f"{DIR}/goodgirl_b64.txt").read(),
        "genero": "feminino",
    },
    {
        "marca": "Jean Paul Gaultier",
        "nome": "Le Male Elixir",
        "tipo": "Parfum · 75 ou 125 ml",
        "frase": "Amadeirado, quente e intenso.",
        "notas": "Menta, lavanda, benjoim, fava tonka",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/1o6y2KF",
        "links": [("75 ml", "https://meli.la/1o6y2KF"), ("125 ml", "https://meli.la/11c1TX9")],
        "img": open(f"{DIR}/elixir_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Armaf",
        "nome": "Club de Nuit Intense Man",
        "tipo": "Eau de Toilette · 105 ml",
        "frase": "Frutado, fresco e amadeirado.",
        "notas": "Abacaxi, bétula, âmbar-gris",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/1aru5Yo",
        "img": open(f"{DIR}/cdni_b64.txt").read(),
        "genero": "masculino",
    },
            {
        "marca": "Giorgio Armani",
        "nome": "Armani Code",
        "tipo": "Eau de Parfum · 125 ou 50 ml",
        "frase": "Fresco, aromático e quente.",
        "notas": "Bergamota, lavanda, fava tonka",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/1Ydyyqn",
        "links": [("125 ml", "https://meli.la/1Ydyyqn"), ("50 ml", "https://meli.la/2iogCtV")],
        "img": open(f"{DIR}/code_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Giorgio Armani",
        "nome": "Acqua di Giò Profondo",
        "tipo": "Eau de Parfum · 200 ou 50 ml",
        "frase": "Aquático, fresco e profundo.",
        "notas": "Notas marinhas, lavanda, patchouli",
        "ocasiao": "Dia a dia, trabalho e calor",
        "link": "https://meli.la/2dYPy1w",
        "links": [("200 ml", "https://meli.la/2dYPy1w"), ("50 ml", "https://meli.la/24KSejS")],
        "img": open(f"{DIR}/adgp_b64.txt").read(),
        "genero": "masculino",
    },
        {
        "marca": "Jean Paul Gaultier",
        "nome": "Le Beau Le Parfum",
        "tipo": "Eau de Parfum Intense · 125 ml",
        "frase": "Tropical, cremoso e intenso.",
        "notas": "Abacaxi, coco, fava tonka, sândalo",
        "ocasiao": "Dia e noite, encontros e festas",
        "link": "https://meli.la/1etsu3U",
        "img": open(f"{DIR}/lblp_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Jean Paul Gaultier",
        "nome": "Scandal Pour Homme Absolu",
        "tipo": "Parfum Concentré · 50 ml",
        "frase": "Amadeirado, doce e opulento.",
        "notas": "Castanha, ameixa mirabelle, sândalo",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/2hia2p7",
        "img": open(f"{DIR}/scandal_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Yves Saint Laurent",
        "nome": "Y",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Fresco, aromático e amadeirado.",
        "notas": "Maçã, sálvia, fava tonka",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/1xn41xj",
        "img": open(f"{DIR}/ysly_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Azzaro",
        "nome": "The Most Wanted",
        "tipo": "Eau de Parfum Intense · 100 ou 50 ml",
        "frase": "Doce, quente e intenso.",
        "notas": "Cardamomo, caramelo, madeira ambarada",
        "ocasiao": "Noite, encontros e baladas",
        "link": "https://meli.la/1Perqkn",
        "links": [("100 ml", "https://meli.la/1Perqkn"), ("50 ml", "https://meli.la/1tzcRU9")],
        "img": open(f"{DIR}/tmw_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Rabanne",
        "nome": "Invictus Parfum",
        "tipo": "Parfum · 50, 100 ou 200 ml",
        "frase": "Aquático, aromático e amadeirado.",
        "notas": "Lavanda, notas marinhas, sândalo",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/2uJ57BW",
        "links": [("200 ml", "https://meli.la/29u2aKd"), ("100 ml", "https://meli.la/2uJ57BW"), ("50 ml", "https://meli.la/126QSV7")],
        "img": open(f"{DIR}/invictus_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Rabanne",
        "nome": "Invictus",
        "tipo": "Eau de Toilette · 50, 100 ou 200 ml",
        "frase": "Fresco, aquático e amadeirado.",
        "notas": "Toranja, acorde marinho, louro, guaiaco",
        "ocasiao": "Dia a dia, academia e dias quentes",
        "link": "https://meli.la/1Y9EGB2",
        "links": [("100 ml", "https://meli.la/1Y9EGB2"), ("200 ml", "https://meli.la/1RYsHTh"), ("50 ml", "https://meli.la/14yBzAq")],
        "img": open(f"{DIR}/invictus_edt_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Rabanne",
        "nome": "Invictus Victory Absolu",
        "tipo": "Parfum Intense · 100 ml",
        "frase": "Especiado, ambarado e amadeirado.",
        "notas": "Pimenta preta, âmbar cinza, incenso, sândalo",
        "ocasiao": "Noite, festas e dias frios",
        "link": "https://meli.la/1H8nYds",
        "img": open(f"{DIR}/victory_absolu_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Azzaro",
        "nome": "Wanted",
        "tipo": "Eau de Toilette · 50 ml",
        "frase": "Cítrico, especiado e amadeirado.",
        "notas": "Limão, gengibre, cardamomo, fava tonka",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/1Tu3VPF",
        "img": open(f"{DIR}/wanted_b64.txt").read(),
        "genero": "masculino",
    },    {
        "marca": "Sospiro",
        "nome": "Vibrato",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Cítrico, floral e amadeirado.",
        "notas": "Toranja, bergamota, gengibre, cedro",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/2P3Ukvw",
        "img": open(f"{DIR}/vibrato_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Rabanne",
        "nome": "1 Million Black",
        "tipo": "Eau de Parfum · 30, 50, 100 ou 200 ml",
        "frase": "Doce, quente e amadeirado.",
        "notas": "Abacaxi, cardamomo, laranja sanguínea, baunilha, coco, sálvia, fava tonka, madeira de ébano, patchouli",
        "ocasiao": "Noite, festas e dias frios",
        "link": "https://meli.la/2XcMEGz",
        "links": [("100 ml", "https://meli.la/2XcMEGz"), ("200 ml", "https://meli.la/1wzAvVV"), ("50 ml", "https://meli.la/1GHhuGB")],
        "img": open(f"{DIR}/million_black_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Rabanne",
        "nome": "1 Million",
        "tipo": "Eau de Toilette · 50 ml",
        "frase": "Especiado, doce e amadeirado.",
        "notas": "Toranja, canela, rosa, couro",
        "ocasiao": "Noite, festas e encontros",
        "link": "https://meli.la/2Dvm7W1",
        "img": open(f"{DIR}/million_edt_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Giorgio Armani",
        "nome": "Acqua di Giò Profondo EDT",
        "tipo": "Eau de Toilette · 50 ou 100 ml",
        "frase": "Aquático, cítrico e mineral.",
        "notas": "Toranja, lavanda, notas marinhas, patchouli",
        "ocasiao": "Dia a dia, trabalho e dias quentes",
        "link": "https://meli.la/1RVGE8w",
        "links": [("50 ml", "https://meli.la/1RVGE8w"), ("100 ml", "https://meli.la/2mSknTB")],
        "img": open(f"{DIR}/adgp_edt_b64.txt").read(),
        "genero": "masculino",
    },    {
        "marca": "Carolina Herrera",
        "nome": "Good Girl Jasmine Absolute",
        "tipo": "Eau de Parfum · 30, 50 ou 80 ml",
        "frase": "Floral, doce e caramelado.",
        "notas": "Jasmim, amêndoa, caramelo toffee, fava tonka",
        "ocasiao": "Noite, encontros e festas",
        "link": "https://meli.la/32DCdgw",
        "links": [("80 ml", "https://meli.la/32DCdgw"), ("50 ml", "https://meli.la/1PT33Sr"), ("30 ml", "https://meli.la/2an6Fak")],
        "img": open(f"{DIR}/gg_jasmine_b64.txt").read(),
        "genero": "feminino",
    },    {
        "marca": "Lattafa",
        "nome": "Khamrah",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Doce, quente e especiado.",
        "notas": "Canela, tâmaras, praliné, baunilha",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/1dm1LCv",
        "img": open(f"{DIR}/khamrah_b64.txt").read(),
        "genero": "compartilhavel",
    },

    {
        "marca": "Carolina Herrera",
        "nome": "Bad Boy Extreme",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Quente, amadeirado e intenso.",
        "notas": "Gengibre, cacau, vetiver, fava tonka",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/2Kcd3PQ",
        "img": open(f"{DIR}/bad_boy_extreme_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Mercedes-Benz",
        "nome": "Club Black",
        "tipo": "Eau de Toilette · 100 ml",
        "frase": "Ambarado, quente e viciante.",
        "notas": "Bergamota, incenso, baunilha, benjoim",
        "ocasiao": "Noite, festas e dias frios",
        "link": "https://meli.la/1qb4y4b",
        "img": open(f"{DIR}/club_black_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Mykonos",
        "nome": "Glitch",
        "tipo": "Extrait de Parfum · 100 ml",
        "frase": "Frutado, defumado e amadeirado.",
        "notas": "Abacaxi defumado, bergamota, lavanda, patchouli",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/2Nhdkj5",
        "img": open(f"{DIR}/glitch_b64.txt").read(),
        "genero": "masculino",
    },

    {
        "marca": "Lattafa",
        "nome": "Fakhar Black",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Fresco, aromático e amadeirado.",
        "notas": "Maçã, bergamota, lavanda, fava tonka",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/2VybkuP",
        "img": open(f"{DIR}/fakhar_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Granado",
        "nome": "Fervo Intenso",
        "tipo": "Parfum · 75 ml",
        "frase": "Gourmand, quente e marcante.",
        "notas": "Laranja, cachaça, cacau, sândalo",
        "ocasiao": "Noite, festas e dias frios",
        "link": "https://meli.la/2LWxidM",
        "img": open(f"{DIR}/fervo_b64.txt").read(),
        "genero": "compartilhavel",
    },

    {
        "marca": "Bidaya Parfums",
        "nome": "Maktub Gold",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Cítrico, especiado e baunilhado.",
        "notas": "Laranja, gengibre, pera, baunilha",
        "ocasiao": "Dia a dia, trabalho e encontros",
        "link": "https://meli.la/2f8VN3w",
        "img": open(f"{DIR}/maktub_gold_b64.txt").read(),
        "genero": "compartilhavel",
    },
    {
        "marca": "Bidaya Parfums",
        "nome": "S*x on the Rocks",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Gelado na saída, quente e gourmand no fundo.",
        "notas": "Limão, conhaque, caramelo, baunilha",
        "ocasiao": "Noite, festas e encontros",
        "link": "https://meli.la/1hDXs7x",
        "img": open(f"{DIR}/sotr_b64.txt").read(),
        "genero": "compartilhavel",
    },
    {
        "marca": "Rasasi",
        "nome": "Hawas For Him",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Frutado, cítrico e aquático.",
        "notas": "Maçã, bergamota, canela, âmbar cinza",
        "ocasiao": "Dia a dia, calor e festas",
        "link": "https://meli.la/31sXj6d",
        "img": open(f"{DIR}/hawas_b64.txt").read(),
        "genero": "masculino",
    },

    {
        "marca": "Emporio Armani",
        "nome": "Stronger With You Powerfully",
        "tipo": "Eau de Parfum · 100 ou 50 ml",
        "frase": "Doce, defumado e intenso.",
        "notas": "Tangerina, cereja, lavanda, castanha, baunilha",
        "ocasiao": "Noite, encontros e dias frios",
        "link": "https://meli.la/14is54T",
        "links": [("100 ml", "https://meli.la/14is54T"), ("50 ml", "https://meli.la/1U6XVDM")],
        "img": open(f"{DIR}/swyp_b64.txt").read(),
        "genero": "masculino",
    },
    {
        "marca": "Lab 8",
        "nome": "Effervescent Summer",
        "tipo": "Eau de Parfum · 100 ml",
        "frase": "Cítrico, tropical e vibrante.",
        "notas": "Manga, limão siciliano, gengibre, âmbar branco",
        "ocasiao": "Dia a dia, calor e praia",
        "link": "https://meli.la/2DzmBB9",
        "img": open(f"{DIR}/effsummer_b64.txt").read(),
        "genero": "compartilhavel",
    },
]

GENERO = {
    "Asad Bourbon": "masculino",
    "Liquid Brun": "masculino",
    "Stronger With You": "masculino",
    "Effervescent": "compartilhavel",
    "Supremacy Collector's Edition": "compartilhavel",
    "Elliur": "compartilhavel",
    "Le Male Le Parfum": "masculino",
    "Libre": "feminino",
    "MYSLF": "masculino",
    "Bossa": "compartilhavel",
    "Maktub La Vie": "compartilhavel",
    "Floratta Red Passion": "feminino",
}
ROTULO = {"masculino": "Masculino", "feminino": "Feminino", "compartilhavel": "Compartilhável"}

DESIGNERS = [
    "Y", "Libre", "Le Male Le Parfum", "Club Black", "Stronger With You Powerfully", "Armani Code", "Bad Boy Extreme", "1 Million Black", "1 Million", "Le Male Elixir", "Stronger With You", "Glitch",
    "Acqua di Giò Profondo", "Acqua di Giò Profondo EDT", "Le Beau", "Scandal Pour Homme Absolu",
    "MYSLF", "Good Girl", "Good Girl Jasmine Absolute", "Phantom", "Invictus Parfum", "Invictus Victory Absolu", "Invictus", "The Most Wanted", "Wanted", "Le Beau Le Parfum", "Vibrato",
]
ARABES = [
    "Club de Nuit Intense Man", "Khamrah", "S*x on the Rocks", "Asad Bourbon", "Maktub Gold", "Fakhar Black", "Liquid Brun", "Hawas For Him", "Supremacy Collector's Edition",
    "Maktub La Vie", "Yara", "Elliur", "Habibi King",
]
NACIONAIS = ["Floratta Red Passion", "Fervo Intenso", "Effervescent", "Effervescent Summer", "The Blend Bourbon", "Bossa", "Egeo Vanilla Ubesession"]
TOP = []
_d, _a = list(DESIGNERS), list(ARABES)
while _d or _a:
    TOP += _d[:2] + _a[:1]
    _d, _a = _d[2:], _a[1:]
TOP += NACIONAIS
PRIMEIROS = ["Vibrato"]  # fixados no topo
TOP = PRIMEIROS + [n for n in TOP if n not in PRIMEIROS]
DESTAQUE = {
    "Club Black": "+5 mil vendidos",
    "Club de Nuit Intense Man": "+50 mil vendidos",
    "Asad Bourbon": "Mais vendido",
    "Yara": "+10 mil vendidos",
    "Libre": "Mais vendido",
    "Floratta Red Passion": "+10 mil vendidos",
    "Maktub La Vie": "Mais vendido",
    "Effervescent": "+10 mil vendidos",
    "Elliur": "Mais vendido",
}
_rank = {n: i for i, n in enumerate(TOP)}
PERFUMES = sorted(PERFUMES, key=lambda p: _rank.get(p["nome"], len(TOP)))

VENDEDOR = {
    "Effervescent Summer": ("LAB 8", "oficial"),
    "Stronger With You Powerfully": ("Armani Beauty", "oficial"),
    "Maktub Gold": ("KLASSEY", "oficial"),
    "S*x on the Rocks": ("KLASSEY", "oficial"),
    "Hawas For Him": ("Rocha Importados", "oficial"),
    "Fervo Intenso": ("Beleza na Web", "oficial"),
    "Bad Boy Extreme": ("Glam Perfumes", "oficial"),
    "Club Black": ("Sieno", "lider"),
    "Glitch": ("VICAZ", "oficial"),  # 17/12: link novo na loja oficial VICAZ
    "Asad Bourbon": ("KID'S LIFE", "oficial"),
    "Liquid Brun": ("Lipx", "oficial"),
    "Vibrato": ("KLASSEY", "oficial"),
    "1 Million Black": ("Rabanne", "oficial"),
    "1 Million": ("Rabanne", "oficial"),
    "Acqua di Giò Profondo EDT": ("Armani Beauty", "oficial"),
    "Good Girl Jasmine Absolute": ("Carolina Herrera", "oficial"),
    "Khamrah": ("RAVISTORESP", "lider"),
    "Stronger With You": ("Armani Beauty", "oficial"),
    "Effervescent": ("LAB8", "oficial"),
    "Supremacy Collector's Edition": ("Lipx", "oficial"),
    "Elliur": ("KLASSEY", "oficial"),
    "Le Male Le Parfum": ("Jean Paul Gaultier", "oficial"),
    "Libre": ("Sieno", "lider"),
    "MYSLF": ("Sieno", "lider"),
    "Bossa": ("VITRINE DIGITAL SHOP", "lider"),
    "Maktub La Vie": ("SVBPRIME", "lider"),
    "Floratta Red Passion": ("GLAMOURVARIEDADES", "lider"),
    "Yara": ("Lipx", "oficial"),
    "Egeo Vanilla Ubesession": ("passosbarbara", "lider"),
    "Le Beau": ("GRIFES & ESTILO", "oficial"),
    "Phantom": ("Rabanne", "oficial"),
    "The Blend Bourbon": ("O Boticário", "oficial"),
    "Habibi King": ("KLASSEY", "oficial"),
    "Good Girl": ("Carolina Herrera", "oficial"),
    "Le Male Elixir": ("Jean Paul Gaultier", "oficial"),
    "Club de Nuit Intense Man": ("HIGGORMENEZES", "lider"),
    "Armani Code": ("Armani Beauty", "oficial"),
    "Acqua di Giò Profondo": ("Armani Beauty", "oficial"),
    "Scandal Pour Homme Absolu": ("Jean Paul Gaultier", "oficial"),
    "Le Beau Le Parfum": ("Jean Paul Gaultier", "oficial"),
    "Y": ("Sieno", "lider"),
    "The Most Wanted": ("Azzaro", "oficial"),
    "Wanted": ("Azzaro", "oficial"),
    "Invictus Parfum": ("Rabanne", "oficial"),
    "Invictus": ("Rabanne", "oficial"),
    "Invictus Victory Absolu": ("Beleza na Web", "oficial"),
}
SELO = {"oficial": "Loja oficial ✓", "lider": "MercadoLíder"}
CONFIANCA = {
    "Yara": ["Nota 4,8 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", "NF-e verificada (nota fiscal)"],
    "Khamrah": ["Nota 4,8 · +1.000 vendidos", "MercadoLíder · +10 mil vendas", "NF-e verificada (nota fiscal)"],
    "Effervescent Summer": ["Nota 4,8 · +10 mil vendidos", "1º mais vendido da Lab 8", "NF-e verificada (nota fiscal)"],
    "Hawas For Him": ["+50 mil vendas", "NF-e verificada (nota fiscal)"],
    "Maktub Gold": ["Nota 4,9 · +1.000 vendidos", "NF-e verificada (nota fiscal)"],
    "Fakhar Black": ["Nota 4,8 · +10 mil vendidos"],
    "Fervo Intenso": ["Nota 4,9 · +1.000 vendidos"],
    "Club Black": ["+500 mil vendas", "NF-e verificada (nota fiscal)", "Envio Full"],
    "Glitch": ["Nota 5,0 · +50 vendidos", "Loja oficial VICAZ · +5 mil vendas"],
    "Supremacy Collector's Edition": ["Loja oficial Lipx · +250 mil vendas", "NF-e verificada (nota fiscal)"],
    "Elliur": ["Nota 4,8 · +5 mil vendidos", "Loja oficial KLASSEY · +50 mil vendas", "NF-e verificada (nota fiscal)"],
    "Bossa": ["Nota 4,9 · +1000 vendidos", "MercadoLíder Vitrine Digital Shop · +10 mil vendas", "NF-e verificada (nota fiscal)"],
    "Egeo Vanilla Ubesession": ["Nota 4,8 · +1000 vendidos", "MercadoLíder passosbarbara · +100 mil vendas", "NF-e verificada (nota fiscal)"],
    "Libre": ["+500 mil vendas", "NF-e verificada (nota fiscal)", "Envio Full"],
    "MYSLF": ["+500 mil vendas", "NF-e verificada (nota fiscal)", "Envio Full"],
    "Maktub La Vie": ["Nota 4,9 · +5 mil vendidos", "NF-e verificada (nota fiscal)", "Envio Full"],
    "Floratta Red Passion": ["Nota 4,9 · +10 mil vendidos", "NF-e verificada (nota fiscal)", "Envio Full"],
    "Habibi King": ["Nota 4,8 · +1.000 vendidos", "Loja oficial KLASSEY · +50 mil vendas", "NF-e verificada (nota fiscal)"],
    "Club de Nuit Intense Man": ["Nota 4,8 · +50 mil vendidos", "NF-e verificada (nota fiscal)", "Envio Full"],
    "Y": ["+500 mil vendas", "NF-e verificada (nota fiscal)", "Envio Full"],
}

OFERTAS = {  # descontos conferidos entre 21 e 26/11
    "The Most Wanted": 53, "Stronger With You": 47, "Invictus Parfum": 53, "Acqua di Giò Profondo": 40,
    "Le Male Le Parfum": 37, "Invictus": 51, "Club de Nuit Intense Man": 24, "Effervescent": 21,
    "Good Girl Jasmine Absolute": 24, "Le Beau": 28, "Wanted": 42, "Invictus Victory Absolu": 50, "1 Million": 39,
    "Club Black": 64, "Liquid Brun": 41, "Le Male Elixir": 43, "Good Girl": 39, "Habibi King": 44,
    "Bad Boy Extreme": 30, "Elliur": 35, "Phantom": 35, "MYSLF": 23, "Glitch": 19, "Vibrato": 15,
    "Acqua di Giò Profondo EDT": 48, "Fervo Intenso": 31, "Maktub La Vie": 32,
    "Le Beau Le Parfum": 20, "The Blend Bourbon": 15,
    "Egeo Vanilla Ubesession": 15, "Fakhar Black": 13, "Maktub Gold": 34, "S*x on the Rocks": 33, "Stronger With You Powerfully": 46,
    "Armani Code": 34,
}
OFERTAS_BF = OFERTAS  # Black Friday acabou: descontos guardados, fora do site
OFERTAS = {  # descontos conferidos em 27/12 (só sem cupom/Pix, mínimo 20%, maior desconto entre os tamanhos)
    "Effervescent": 55, "Club de Nuit Elite": 53, "Attar Al Wesal": 50, "Azzaro Sport": 48,
    "1 Million Royal": 46, "Pacific Aura": 45, "La Vie Est Belle": 45, "Power of You": 45, "Idôle": 45,
    "Stronger With You": 44, "Bade'e Al Oud for Glory": 44, "Million Gold": 44, "Invictus Parfum": 43,
    "1 Million Golden Oud": 43, "Habibi Prince": 42, "Angel": 40, "1 Million Parfum": 40, "Fakhar Black": 39,
    "Acqua di Giò Profondo": 39, "Phantom": 39, "Invictus Victory Absolu": 39, "Le Male Elixir": 38,
    "Invictus": 38, "Million Gold Elixir": 38, "Bad Boy": 38, "CH Men": 38, "My Way": 38, "1 Million": 37,
    "Good Girl Blush Elixir": 37, "Sì": 37, "Chrome": 37, "Wanted": 36, "Maahir Honor": 36, "Lady Million": 36,
    "Le Male Le Parfum": 34, "212 VIP Black": 34, "Good Girl": 33, "Nocturno Elixir": 33,
    "Forever Wanted Elixir": 33, "S*x on the Rocks": 32, "9pm": 32, "Scandal": 32, "Liquid Brun": 31,
    "Sabah Al Ward": 31, "Elliur": 30, "Blind Ecstasy": 30, "Very Good Girl": 30, "Good Girl Blush": 30,
    "Scandal Pour Homme Absolu": 29, "Club de Nuit Intense Man": 28, "Maktub Gold": 28,
    "Acqua di Giò Profondo EDT": 28, "Good Girl Jasmine Absolute": 28, "Asad Elixir": 28, "212 VIP Rosé": 28,
    "Asad": 28, "Acqua di Giò": 27, "1 Million Black": 26, "Le Beau": 26, "9pm Elixir": 26,
    "Invictus Elixir": 26, "Supremacy Collector's Edition": 25, "Le Beau Le Parfum": 25, "Khamrah Qahwa": 24,
    "1 Million Lucky": 24, "The Kingdom": 22, "Armani Code": 21, "Bad Boy Extreme": 21,
    "Egeo Vanilla Ubesession": 21, "Sabah Al Ward Sugar": 20, "GOAT Body Splash": 20, "La Bomba": 20,
    "La Belle": 20, "Le Male": 20,
}

OCULTOS = {"Fervo Intenso", "Vibrato", "Salvo Intense",  # 09/12: fora a pedido do Caio
           "Hawas Black", "9pm Rebel", "Opulent Dubai",  # 13/12: pausado ou link quebrado
           "Glitch", "Bareeq Al Dhahab", "Spectre Ghost", "Island",  # 27/12: link quebrado (abre a lista)
           "Essencial Sentir Intenso", "Essencial Sentir"}  # 27/12: link quebrado / anúncio pausado
PERFUMES = [p for p in PERFUMES if p["nome"] not in OCULTOS]
BTN_OF = '<button type="button" id="f-ofertas" data-f="ofertas" aria-pressed="false">Ofertas</button>' if OFERTAS else ''
INSPIRADO = {
    "Club de Nuit Intense Man": ("Lembra o", "Aventus", "Creed"),
    "Khamrah": ("Lembra o", "Angels’ Share", "Kilian"),
    "Liquid Brun": ("Lembra o", "Althaïr", "Parfums de Marly"),
    "Effervescent": ("Inspirado no", "Vibrato", "Sospiro"),
    "Effervescent Summer": ("Inspirado no", "Vibrato + God of Fire", "Sospiro e da Stéphane Humbert Lucas"),
    "Glitch": ("Inspirado no", "Absolu Aventus", "Creed"),
    "Habibi King": ("Inspirado no", "Althaïr", "Parfums de Marly"),
    "Maktub La Vie": ("Inspirado no", "God of Fire", "Stéphane Humbert Lucas"),
    "Maktub Gold": ("Inspirado no", "Erba Gold", "Xerjoff"),
    "S*x on the Rocks": ("Inspirado no", "Angels’ Share on the Rocks", "Kilian"),
}

LEMBRA = {
    "Hawas For Him": ("Lembra o", "Invictus Aqua", "Rabanne"),
    "Fakhar Black": ("Lembra o", "Y", "Yves Saint Laurent"),
}

# Aprovados pelo Caio em 03/12/2026 (lojas oficiais)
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
        "link": "https://meli.la/29M1V1Y",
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
        "link": "https://meli.la/2tneHNB",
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

# Árabes aprovados pelo Caio em 04/12/2026 (Lipx, Turathi Blue pela Sieno)
# Fotos: endereço direto do Mercado Livre (IMGURL), sem cópia local.
ML = "https://http2.mlstatic.com/"
NOVOS2 = [
    {"marca": "Maison Alhambra", "nome": "Salvo Intense", "img": open(f"{DIR}/salvo_intense_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Fresco, apimentado e marcante.", "notas": "Bergamota, lavanda, pimenta, ambroxan, baunilha",
     "ocasiao": "Dia a dia, trabalho e noite", "link": "https://meli.la/1bVtYBN", "genero": "masculino"},
    {"marca": "Lattafa", "nome": "The Kingdom", "img": open(f"{DIR}/the_kingdom_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Doce, aromático e envolvente.", "notas": "Lavanda, menta, tabaco, baunilha, fava tonka",
     "ocasiao": "Noite, encontros e dias frios", "link": "https://meli.la/2wHis2A", "genero": "masculino"},
    {"marca": "Lattafa", "nome": "Asad Elixir", "img": open(f"{DIR}/asad_elixir_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Quente, esfumaçado e intenso.", "notas": "Pimenta rosa, açafrão, tabaco, cedro, baunilha, olíbano",
     "ocasiao": "Noite, eventos e dias frios", "link": "https://meli.la/2kcReCQ", "genero": "masculino"},
    {"marca": "Al Wataniah", "nome": "Sabah Al Ward", "img": open(f"{DIR}/sabah_al_ward_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Floral, doce e achocolatado.", "notas": "Tangerina, flor de laranjeira, cacau, jasmim, baunilha, fava tonka",
     "ocasiao": "Noite, encontros e dias frios", "link": "https://meli.la/28MsgWG", "genero": "feminino"},
    {"marca": "Al Wataniah", "nome": "Attar Al Wesal", "img": open(f"{DIR}/attar_al_wesal_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Doce, fresco e apimentado.", "notas": "Lavanda, pera, menta, canela, baunilha, cedro",
     "ocasiao": "Dia a dia, noite e encontros", "link": "https://meli.la/2ku6eGG", "genero": "masculino"},
    {"marca": "Al Wataniah", "nome": "Bareeq Al Dhahab", "img": open(f"{DIR}/bareeq_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Quente, ambarado e luxuoso.", "notas": "Rosa, açafrão, pimenta, incenso, âmbar, almíscar",
     "ocasiao": "Noite, eventos e dias frios", "link": "https://meli.la/1RZ8RTf", "genero": "masculino"},
    {"marca": "Afnan", "nome": "Turathi Blue", "img": open(f"{DIR}/turathi_blue_b64.txt").read(), "tipo": "Eau de Parfum · 90 ml",
     "frase": "Cítrico, fresco e magnético.", "notas": "Toranja, bergamota, tangerina, âmbar, madeiras, almíscar",
     "ocasiao": "Dia a dia, trabalho e calor", "link": "https://meli.la/2VVsd6N", "genero": "masculino"},
    {"marca": "Al Wataniah", "nome": "Sabah Al Ward Sugar", "img": open(f"{DIR}/sabah_sugar_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Frutado, doce e radiante.", "notas": "Morango, framboesa, cereja, violeta, jasmim, baunilha, almíscar",
     "ocasiao": "Dia a dia, encontros e calor", "link": "https://meli.la/1bviBi1", "genero": "feminino"},
    {"marca": "French Avenue", "nome": "Vulcan Feu", "img": open(f"{DIR}/vulcan_feu_b64.txt").read(), "tipo": "Eau de Parfum · 100 ml",
     "frase": "Tropical, frutado e vibrante.", "notas": "Manga, limão, gengibre, jasmim, praliné, fava tonka, cedro",
     "ocasiao": "Dia a dia, praia e calor", "link": "https://meli.la/2LiV6j7", "genero": "compartilhavel"},
]
IMGURL = {}  # fotos agora locais (estilo do site)
PERFUMES = PERFUMES + NOVOS2
ARABES = list(ARABES) + [p["nome"] for p in NOVOS2]
LEMBRA.update({
    "Salvo Intense": ("Lembra o", "Sauvage", "Dior"),
    "The Kingdom": ("Lembra o", "Le Male Elixir", "Jean Paul Gaultier"),
    "Attar Al Wesal": ("Lembra o", "Ultra Male", "Jean Paul Gaultier"),
    "Turathi Blue": ("Lembra o", "Tygar", "Bvlgari"),
})
INSPIRADO.update({"Vulcan Feu": ("Inspirado no", "God of Fire", "Stéphane Humbert Lucas")})
_LIPX = ["Sabah Al Ward Sugar", "Salvo Intense", "The Kingdom", "Asad Elixir", "Sabah Al Ward", "Attar Al Wesal", "Bareeq Al Dhahab"]
VENDEDOR.update({n: ("Lipx", "oficial") for n in _LIPX})
VENDEDOR["Turathi Blue"] = ("Sieno", "lider")
VENDEDOR["Vulcan Feu"] = ("KLASSEY", "oficial")  # 17/12: link novo na loja oficial KLASSEY
_NF = "NF-e verificada (nota fiscal)"
CONFIANCA.update({
    "Salvo Intense": ["Nota 4,7 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "The Kingdom": ["Nota 4,9 · +5 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Asad Elixir": ["Nota 4,8 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Sabah Al Ward": ["Nota 4,6 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Attar Al Wesal": ["Nota 4,8 · +10 mil vendidos", "Loja oficial Lipx · +10 mil vendas", _NF],
    "Bareeq Al Dhahab": ["Nota 4,7 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Sabah Al Ward Sugar": ["Nota 4,8 · +10 mil vendidos", "Loja oficial Lipx · +250 mil vendas", _NF],
    "Vulcan Feu": ["Nota 4,8 · +100 vendidos", "Loja oficial KLASSEY · +50 mil vendas", _NF],
    "Turathi Blue": ["Nota 4,8 · +5 mil vendidos", "MercadoLíder Sieno · +750 mil vendas", _NF],
})
PRINCIPAL_EXTRA.update({"Elliur": "aromatico",
    "Salvo Intense": "aromatico", "The Kingdom": "aromatico", "Asad Elixir": "especiado",
    "Sabah Al Ward": "floral", "Attar Al Wesal": "aromatico", "Bareeq Al Dhahab": "oriental",
    "Turathi Blue": "citrico", "Sabah Al Ward Sugar": "floral", "Vulcan Feu": "citrico",
})

# Angel (Mugler) — aprovado pelo Caio em 04/12/2026, loja oficial Mugler
PERFUMES = PERFUMES + [{
    "marca": "Mugler", "nome": "Angel", "img": open(f"{DIR}/angel_b64.txt").read(),
    "tipo": "Eau de Parfum · 25 e 100 ml · refil 100 ml",
    "frase": "Doce, gourmand e marcante.",
    "notas": "Algodão-doce, frutas vermelhas, mel, patchouli, chocolate, baunilha",
    "ocasiao": "Noite, festas e dias frios",
    "link": "https://meli.la/12dzq6P",
    "links": [("100 ml", "https://meli.la/12dzq6P"), ("25 ml", "https://meli.la/1SxL4Rs"), ("Refil 100 ml", "https://meli.la/176Gwjd")],
    "genero": "feminino",
}]
DESIGNERS = list(DESIGNERS) + ["Angel"]
VENDEDOR["Angel"] = ("Mugler", "oficial")
CONFIANCA["Angel"] = ["Nota 4,8 · +5 mil vendidos (100 ml)", "Loja oficial Mugler", "Entrega Full"]
PRINCIPAL_EXTRA.update({"Angel": "gourmand"})

# Pacific Aura (Rayhaan/Lipx) — aprovado pelo Caio em 04/12/2026
PERFUMES = PERFUMES + [{
    "marca": "Rayhaan", "nome": "Pacific Aura", "img": open(f"{DIR}/pacific_aura_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Cítrico, fresco e frutado.",
    "notas": "Bergamota, menta, groselha preta, manjericão, figo, âmbar",
    "ocasiao": "Dia a dia, trabalho e calor",
    "link": "https://meli.la/1aNNPD4",
    "genero": "masculino",
}]
ARABES = list(ARABES) + ["Pacific Aura"]
LEMBRA["Pacific Aura"] = ("Lembra o", "Pacific Chill", "Louis Vuitton")
VENDEDOR["Pacific Aura"] = ("Lipx", "oficial")
CONFIANCA["Pacific Aura"] = ["Nota 4,8 · +500 vendidos", "Loja oficial Lipx · +250 mil vendas", "NF-e verificada (nota fiscal)"]
PRINCIPAL_EXTRA.update({"Pacific Aura": "citrico"})


# La Vie Est Belle, Acqua di Giò EDT e 212 VIP Rosé — aprovados pelo Caio em 04/12/2026 (só lojas oficiais das marcas)
PERFUMES = PERFUMES + [{
    "marca": "Lancôme", "nome": "La Vie Est Belle", "img": open(f"{DIR}/la_vie_est_belle_b64.txt").read(),
    "tipo": "Eau de Parfum · 30 a 150 ml",
    "frase": "Doce, elegante e marcante.",
    "notas": "Íris, pralinê, baunilha, patchouli, pera, groselha preta",
    "ocasiao": "Noite, encontros e dias frios",
    "link": "https://meli.la/2BtVhXu",
    "links": [("100 ml", "https://meli.la/2BtVhXu"), ("50 ml", "https://meli.la/1Wpcww7"),
              ("30 ml", "https://meli.la/19xTYaH"), ("150 ml", "https://meli.la/23CzFha")],
    "genero": "feminino",
}, {
    "marca": "Giorgio Armani", "nome": "Acqua di Giò", "img": open(f"{DIR}/acqua_di_gio_b64.txt").read(),
    "tipo": "Eau de Toilette · 50, 100, 150 ou 200 ml",
    "frase": "Fresco, aquático e clássico.",
    "notas": "Notas marinhas, bergamota, jasmim, alecrim, cedro, patchouli",
    "ocasiao": "Dia a dia, trabalho e calor",
    "link": "https://meli.la/2mpri3d",
    "links": [("50 ml", "https://meli.la/2jPjLXB"), ("100 ml", "https://meli.la/2WNFvdL"), ("150 ml", "https://meli.la/2mpri3d"), ("200 ml", "https://meli.la/1BU6qom")],
    "genero": "masculino",
}, {
    "marca": "Carolina Herrera", "nome": "212 VIP Rosé", "img": open(f"{DIR}/vip_rose_b64.txt").read(),
    "tipo": "Eau de Parfum · 50 e 80 ml",
    "frase": "Floral, frutado e festivo.",
    "notas": "Champanhe rosé, pimenta rosa, flor de pêssego, almíscar, madeiras",
    "ocasiao": "Festas, saídas e dia a dia",
    "link": "https://meli.la/1kaNhhp",
    "links": [("80 ml", "https://meli.la/1kaNhhp"), ("50 ml", "https://meli.la/2SRbe69")],
    "genero": "feminino",
}]
DESIGNERS = list(DESIGNERS) + ["La Vie Est Belle", "Acqua di Giò", "212 VIP Rosé"]
VENDEDOR["La Vie Est Belle"] = ("Lancôme", "oficial")
VENDEDOR["Acqua di Giò"] = ("Armani Beauty", "oficial")
VENDEDOR["212 VIP Rosé"] = ("Carolina Herrera", "oficial")
CONFIANCA["La Vie Est Belle"] = ["Nota 4,8 · +50 mil vendidos", "Loja oficial Lancôme", "Entrega Full"]
CONFIANCA["Acqua di Giò"] = ["Nota 4,7 · +1.000 vendidos (200 ml)", "Loja oficial Armani Beauty", "NF-e verificada (nota fiscal)"]
CONFIANCA["212 VIP Rosé"] = ["+5 mil vendidos", "Loja oficial Carolina Herrera", "Entrega Full"]
PRINCIPAL_EXTRA.update({"La Vie Est Belle": "gourmand", "Acqua di Giò": "aquatico", "212 VIP Rosé": "floral"})
# ofertas destes: ver OFERTAS (conferência 13/12)

# Sem aba Compartilháveis (Caio 04/12): cada perfume vai para Masculino ou Feminino
for _p in PERFUMES:
    _g = _p.get("genero") or GENERO.get(_p["nome"])
    if _g == "compartilhavel":
        _p["genero"] = "feminino" if _p["nome"] in ("Maktub Gold", "Maktub La Vie", "Bossa", "Egeo Vanilla Ubesession") else "masculino"
        GENERO[_p["nome"]] = _p["genero"]


# Lattafa aprovados pelo Caio em 04/12/2026 (lojas oficiais no ML)
PERFUMES = PERFUMES + [{
    "marca": "Lattafa", "nome": "Fakhar Rose", "img": open(f"{DIR}/fakhar_rose_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Floral branco, cremoso e marcante.",
    "notas": "Frutas, lírio, romã, tuberosa, jasmim, gardênia, rosa, baunilha, sândalo",
    "ocasiao": "Encontros, noite e eventos",
    "link": "https://meli.la/2DL8EZf",
    "genero": "feminino",
}, {
    "marca": "Lattafa", "nome": "Eclaire", "img": open(f"{DIR}/eclaire_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Doce, cremoso e aconchegante.",
    "notas": "Caramelo, leite, açúcar, mel, flores brancas, baunilha, praliné",
    "ocasiao": "Dia a dia, encontros e dias frios",
    "link": "https://meli.la/12wHhmZ",
    "genero": "feminino",
}, {
    "marca": "Lattafa", "nome": "Asad", "img": open(f"{DIR}/asad_lattafa_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Especiado, quente e marcante.",
    "notas": "Pimenta-preta, tabaco, abacaxi, patchouli, café, íris, baunilha, âmbar",
    "ocasiao": "Noite, encontros e dias frios",
    "link": "https://meli.la/1kHdfN4",
    "genero": "masculino",
}, {
    "marca": "Lattafa", "nome": "Bade'e Al Oud for Glory", "img": open(f"{DIR}/oud_for_glory_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Amadeirado, defumado e intenso.",
    "notas": "Açafrão, noz-moscada, lavanda, oud, patchouli, almíscar",
    "ocasiao": "Noite, eventos e dias frios",
    "link": "https://meli.la/18hYziF",
    "genero": "masculino",
}, {
    "marca": "Lattafa", "nome": "Qaed Al Fursan", "img": open(f"{DIR}/qaed_al_fursan_b64.txt").read(),
    "tipo": "Eau de Parfum · 90 ml",
    "frase": "Frutado, tropical e amadeirado.",
    "notas": "Abacaxi, açafrão, abeto, jasmim, cedro, âmbar, oud",
    "ocasiao": "Dia a dia, trabalho e calor",
    "link": "https://meli.la/2jKLrs2",
    "genero": "masculino",
}, {
    "marca": "Lattafa", "nome": "Khamrah Qahwa", "img": open(f"{DIR}/khamrah_qahwa_b64.txt").read(),
    "tipo": "Eau de Parfum · 100 ml",
    "frase": "Gourmand, especiado e com café.",
    "notas": "Canela, cardamomo, gengibre, praliné, frutas cristalizadas, café, baunilha, fava tonka",
    "ocasiao": "Noite, festas e dias frios",
    "link": "https://meli.la/1tCEY5G",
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
# ofertas destes: ver OFERTAS (conferência 13/12)

# 1 Million Lucky (loja oficial Rabanne, 07/12)
PERFUMES.append({
        "marca": "Rabanne",
        "nome": "1 Million Lucky",
        "tipo": "Eau de Toilette · 100 ml",
        "frase": "Avelã, mel e madeiras.",
        "notas": "Ameixa, notas ozônicas, toranja, bergamota, avelã, mel, cedro, madeira de cashmere, flor de laranjeira, jasmim, madeira de âmbar, patchouli, vetiver, musgo de carvalho",
        "ocasiao": "Dia a dia, encontros e noite",
        "link": "https://meli.la/1HuQuEF",
        "img": open(f"{DIR}/million_lucky_b64.txt").read(),
        "genero": "masculino",
})
GENERO["1 Million Lucky"] = "masculino"
DESIGNERS = list(DESIGNERS) + ["1 Million Lucky"]

# Linha 1 Million (loja oficial Rabanne, 07/12)
IMGFILE_EXTRA = globals().get("IMGFILE_EXTRA", {})
def _m(nome, img, tipo, frase, notas, ocasiao, links):
    IMGFILE_EXTRA[nome] = img
    return {"marca": "Rabanne", "nome": nome, "img": open(f"{DIR}/{img}_b64.txt").read(), "tipo": tipo, "frase": frase,
            "notas": notas, "ocasiao": ocasiao, "link": links[0][1], "links": links, "genero": "masculino"}
_MILLION = [
    _m("1 Million Parfum", "million_parfum", "Parfum · 50 ou 200 ml", "Tuberosa salgada e couro.",
       "Tuberosa, óleo de monói, notas salgadas, couro, ládano, âmbar cinzento, madeiras", "Noite, verão e encontros",
       [("50 ml", "https://meli.la/2XqpYU9"), ("200 ml", "https://meli.la/2fJacwH")]),
    _m("1 Million Golden Oud", "million_golden_oud", "Parfum Intense · 100 ml", "Oud, couro e açafrão.",
       "Açafrão, noz-moscada, pimenta-preta, bergamota, bálsamo de gurjun, sândalo, patchouli, oud, couro, cedro, ládano", "Noite e dias frios",
       [("100 ml", "https://meli.la/1gHFvhA")]),
    _m("1 Million Elixir", "million_elixir", "Parfum Intense · 100 ml", "Maçã, rosa e baunilha.",
       "Maçã, davana, rosa damascena, cedro, osmanthus, baunilha, fava tonka, patchouli", "Noite, festas e dias frios",
       [("100 ml", "https://meli.la/1Noa9bw")]),
    _m("Million Gold", "million_gold", "Eau de Parfum Intense · 50, 100 ou 200 ml", "Mandarina e sândalo cremoso.",
       "Mandarina, especiarias, cedro, sândalo", "Dia a dia, trabalho e encontros",
       [("100 ml", "https://meli.la/1nrS74p"), ("50 ml", "https://meli.la/1a3SXYV"), ("200 ml", "https://meli.la/2fNP4tz")]),
    _m("Million Gold Elixir", "million_gold_elixir", "Parfum Intense · 100 ou 200 ml", "Baunilha licorosa e sândalo.",
       "Mandarina amarela, sândalo, baunilha", "Noite, encontros e dias frios",
       [("200 ml", "https://meli.la/2ytPqAG"), ("100 ml", "https://meli.la/1XEQhbS")]),
    _m("1 Million Royal", "million_royal", "Parfum · 50 ml", "Lavanda, cardamomo e benjoim.",
       "Cardamomo, tangerina, bergamota, lavanda, sálvia, folha de violeta, benjoim, cedro, patchouli", "Noite, encontros e dias frios",
       [("50 ml", "https://meli.la/1rfxoeY")]),
]
PERFUMES.extend(_MILLION)
for _x in _MILLION:
    GENERO[_x["nome"]] = "masculino"
DESIGNERS = list(DESIGNERS) + [_x["nome"] for _x in _MILLION]
for _x in _MILLION:
    VENDEDOR[_x["nome"]] = ("Jean Paul Gaultier" if "Oud" in _x["nome"] else "Rabanne", "oficial")

# Árabes (loja oficial Lipx, 08/12)
IMGFILE_EXTRA = globals().get("IMGFILE_EXTRA", {})
def _a(marca, nome, img, tipo, frase, notas, ocasiao, link):
    IMGFILE_EXTRA[nome] = img
    return {"marca": marca, "nome": nome, "img": open(f"{DIR}/{img}_b64.txt").read(), "tipo": tipo, "frase": frase,
            "notas": notas, "ocasiao": ocasiao, "link": link, "genero": "masculino"}
_ARAB8 = [
    _a("Rasasi", "Hawas Black", "hawas_black", "Eau de Parfum · 100 ml", "Abacaxi cítrico e musgo.",
       "Bergamota, abacaxi, toranja, patchouli, cedro, jasmim, musgo de carvalho, notas amadeiradas, âmbar", "Dia a dia, trabalho e noite", "https://meli.la/2n3AB1y"),
    _a("Maison Alhambra", "Philos Pura", "philos_pura", "Eau de Parfum · 100 ml", "Cítrico frutado e baunilha.",
       "Laranja siciliana, bergamota, limão siciliano, frutas, almíscar branco, baunilha, âmbar", "Dia a dia, encontros e calor", "https://meli.la/1r7R5nf"),
    _a("Afnan", "9pm", "afnan_9pm", "Eau de Parfum · 100 ml", "Maçã, canela e baunilha.",
       "Maçã, canela, lavanda, bergamota, flor de laranjeira, lírio-do-vale, baunilha, fava tonka, âmbar, patchouli", "Noite, festas e dias frios", "https://meli.la/2qorYrP"),
    _a("Afnan", "9am Dive", "afnan_9am_dive", "Eau de Parfum · 100 ml", "Fresco, aquático e cítrico.",
       "Limão, pimenta rosa, hortelã, groselha preta, maçã, incenso, cedro, gengibre, sândalo, patchouli, jasmim", "Dia a dia, calor e academia", "https://meli.la/2SUqgts"),
    _a("French Avenue", "Spectre Ghost", "spectre_ghost", "Eau de Parfum · 80 ml", "Gengibre, cardamomo e baunilha.",
       "Gengibre, bergamota, pimenta rosa, cardamomo, groselha preta, rosa, baunilha, sândalo, benjoim, cedro, âmbar", "Noite, encontros e dias frios", "https://meli.la/1VpZ1Uf"),
]
PERFUMES.extend(_ARAB8)
ARABES = list(ARABES) + [_x["nome"] for _x in _ARAB8]
LEMBRA.update({"Hawas Black": ("Lembra o", "Hacivat", "Nishane"), "Philos Pura": ("Lembra o", "Erba Pura", "Xerjoff"),
               "9pm": ("Lembra o", "Ultra Male", "Jean Paul Gaultier"), "Spectre Ghost": ("Lembra o", "Ani", "Nishane")})
for _x in _ARAB8:
    GENERO[_x["nome"]] = "masculino"
    VENDEDOR[_x["nome"]] = ("Lipx", "oficial")

_CDNE = _a("Armaf", "Club de Nuit Elite", "club_elite", "Eau de Parfum · 105 ml", "Chá verde, maçã e rosa.",
    "Chá verde, bergamota, pimenta de Sichuan, maçã, pimenta rosa, rosa de maio, groselha preta, notas aromáticas, gerânio, notas terrosas, vetiver, almíscar, cedro, cashmeran, âmbar",
    "Dia a dia, trabalho e calor", "https://meli.la/2ofRbLC")
PERFUMES.append(_CDNE); ARABES = list(ARABES) + ["Club de Nuit Elite"]
GENERO["Club de Nuit Elite"] = "masculino"; VENDEDOR["Club de Nuit Elite"] = ("Lipx", "oficial")

# 09/12: Fakhar Black, Yara, Sabah Al Ward Sugar e Pacific Aura voltam com links da loja oficial KLASSEY; 9pm Elixir novo
_KL = "Loja oficial KLASSEY · +50 mil vendas"
for _n, _c in [("Fakhar Black", "Nota 4,8 · +5 mil vendidos"), ("Yara", "Nota 4,8 · +50 mil vendidos"),
               ("Sabah Al Ward Sugar", "Nota 4,8 · +10 mil vendidos"), ("Pacific Aura", "Nota 4,8 · +10 mil vendidos")]:
    VENDEDOR[_n] = ("KLASSEY", "oficial"); CONFIANCA[_n] = [_c, _KL, "NF-e verificada (nota fiscal)"]
_9E = _a("Afnan", "9pm Elixir", "afnan_9pm_elixir", "Parfum Intense · 100 ml", "Cardamomo, couro e baunilha.",
    "Cardamomo, noz-moscada, elemi, pimenta-da-jamaica, couro, lavanda, baunilha, patchouli, ládano, cisto",
    "Noite, encontros e dias frios", "https://meli.la/29abpA7")
PERFUMES.append(_9E); ARABES = list(ARABES) + ["9pm Elixir"]
GENERO["9pm Elixir"] = "masculino"; VENDEDOR["9pm Elixir"] = ("KLASSEY", "oficial")
CONFIANCA["9pm Elixir"] = ["Nota 4,8 · +100 vendidos", _KL, "NF-e verificada (nota fiscal)"]

# 09/12: novos da loja oficial KLASSEY
_KLN = [
    _a("Afnan", "9pm Rebel", "afnan_9pm_rebel", "Eau de Parfum · 100 ml", "Abacaxi, maçã verde e caramelo.",
       "Abacaxi, maçã verde, tangerina, musgo de carvalho, cedro, baunilha, madeiras secas, âmbar cinza, caramelo, almíscar",
       "Dia a dia, festas e encontros", "https://meli.la/1qu52Gx"),
    _a("Lattafa", "Bade'e Al Oud Amethyst", "badee_amethyst", "Eau de Parfum · 100 ml", "Rosa, oud e baunilha.",
       "Pimenta rosa, bergamota, rosa turca, rosa búlgara, jasmim, oud, âmbar, baunilha",
       "Noite, encontros e dias frios", "https://meli.la/32FTp4C"),
    _a("Rayhaan", "Nocturno Elixir", "nocturno_elixir", "Eau de Parfum · 100 ml", "Limão, lavanda e sândalo.",
       "Raspas de limão, bergamota, hortelã, artemísia, lavanda, gerânio, abacaxi, sândalo",
       "Dia a dia, trabalho e encontros", "https://meli.la/32kcmcT"),
]
PERFUMES.extend(_KLN); ARABES = list(ARABES) + [_x["nome"] for _x in _KLN]
LEMBRA["Nocturno Elixir"] = ("Lembra o", "Bleu de Chanel L'Exclusif", "Chanel")
LEMBRA["9pm Rebel"] = ("Lembra uma mistura de", "Aventus e Baccarat Rouge 540", "Creed e da Maison Francis Kurkdjian")
for _x, _c in zip(_KLN, ["Nota 4,8 · +5 mil vendidos", "Nota 4,8 · +5 mil vendidos", "Nota 4,8 · +1.000 vendidos"]):
    GENERO[_x["nome"]] = "masculino"; VENDEDOR[_x["nome"]] = ("KLASSEY", "oficial")
    CONFIANCA[_x["nome"]] = [_c, "Loja oficial KLASSEY · +50 mil vendas", "NF-e verificada (nota fiscal)"]

# 09/12: GOAT body splash (loja oficial Barbours Beauty)
_GOAT = _a("Barbour's", "GOAT Body Splash", "goat_barbours", "Body Splash Intense · 200 ml", "Toranja, gengibre e âmbar.",
    "Toranja, gengibre, âmbar", "Dia a dia, calor e academia", "https://meli.la/1QYGcXz")
PERFUMES.append(_GOAT); NACIONAIS = list(NACIONAIS) + ["GOAT Body Splash"]
GENERO["GOAT Body Splash"] = "masculino"; VENDEDOR["GOAT Body Splash"] = ("Barbours Beauty", "oficial")
CONFIANCA["GOAT Body Splash"] = ["+100 vendidos", "Loja oficial Barbours Beauty", "Body splash by Matheus Ueta"]

# 09/12 noite: Rayhaan Italia (KLASSEY), The Blend EDP (O Boticário)
_N3 = [
    _a("Rayhaan", "Italia", "rayhaan_italia", "Eau de Parfum · 100 ml", "Mel, lavanda e tabaco.",
       "Lavanda, limão, bergamota, mel, canela, cashmeran, jasmim, baunilha, folha de tabaco, fava tonka",
       "Noite, encontros e dias frios", "https://meli.la/2rcUja9"),
    _a("O Boticário", "The Blend", "the_blend_edp", "Eau de Parfum · 100 ml", "Especiado, quente e amadeirado.",
       "Rum, açafrão, lavanda, bergamota, toranja, canela, noz-moscada, cravo, pimenta preta, sândalo, íris, vetiver, ládano, tuberosa, âmbar, guaiaco, benjoim, musgo",
       "Noite, trabalho e dias frios", "https://meli.la/2YVssyY"),
]
PERFUMES.extend(_N3)
ARABES = list(ARABES) + ["Italia"]; NACIONAIS = list(NACIONAIS) + ["The Blend"]
LEMBRA["Italia"] = ("Lembra o", "Naxos", "Xerjoff")
for _x in _N3: GENERO[_x["nome"]] = "masculino"
VENDEDOR["Italia"] = ("KLASSEY", "oficial"); CONFIANCA["Italia"] = ["Lançamento", "Loja oficial KLASSEY · +50 mil vendas", "NF-e verificada (nota fiscal)"]
VENDEDOR["The Blend"] = ("O Boticário", "oficial"); CONFIANCA["The Blend"] = ["Nota 4,8 · +10 mil vendidos", "Loja oficial O Boticário · +50 mil vendas", "NF-e verificada (nota fiscal)"]

# 09/12 noite: Maahir Honor (loja oficial Lattafa) e Opulent Dubai (KLASSEY)
_N4 = [
    _a("Lattafa", "Maahir Honor", "maahir_honor", "Eau de Parfum · 100 ml", "Hortelã, limão e lavanda.",
       "Hortelã, limão, bergamota, tomilho, alecrim, lavanda, jasmim, flor de moringa, almíscar, cedro, âmbar",
       "Dia a dia, trabalho e calor", "https://meli.la/2nWp9Hx"),
    _a("Lattafa", "Opulent Dubai", "opulent_dubai", "Eau de Parfum · 100 ml", "Manga, toranja e gengibre.",
       "Limão, gengibre, toranja, manga, jasmim, violeta, cedro, âmbar cinza, notas amadeiradas, musgo de carvalho, benjoim",
       "Dia a dia, calor e encontros", "https://meli.la/2yzdeyo"),
]
PERFUMES.extend(_N4); ARABES = list(ARABES) + [_x["nome"] for _x in _N4]
LEMBRA["Maahir Honor"] = ("Lembra o", "Torino21", "Xerjoff"); LEMBRA["Opulent Dubai"] = ("Lembra o", "God of Fire", "Stéphane Humbert Lucas")
for _x in _N4: GENERO[_x["nome"]] = "masculino"
VENDEDOR["Maahir Honor"] = ("Lattafa", "oficial"); CONFIANCA["Maahir Honor"] = ["Nota 4,9 · +1.000 vendidos", "Loja oficial Lattafa · +5 mil vendas", "NF-e verificada (nota fiscal)"]
VENDEDOR["Opulent Dubai"] = ("KLASSEY", "oficial"); CONFIANCA["Opulent Dubai"] = ["Lançamento", "Loja oficial KLASSEY · +50 mil vendas", "NF-e verificada (nota fiscal)"]

# 09/12: Hawas Kobra (loja oficial Rocha Importados)
_KOB = _a("Rasasi", "Hawas Kobra", "hawas_kobra", "Eau de Parfum · 100 ml", "Cítrico, gengibre e chá verde.",
    "Gengibre, bergamota, tangerina, chá verde, neroli, canela, almíscar, notas amadeiradas, âmbar",
    "Dia a dia, trabalho e calor", "https://meli.la/1Z69Wxk")
PERFUMES.append(_KOB); ARABES = list(ARABES) + ["Hawas Kobra"]; GENERO["Hawas Kobra"] = "masculino"
LEMBRA["Hawas Kobra"] = ("Lembra o", "Imagination", "Louis Vuitton")
VENDEDOR["Hawas Kobra"] = ("Rocha Importados", "oficial"); CONFIANCA["Hawas Kobra"] = ["Nota 4,8 · +1.000 vendidos", "Loja oficial Rocha Importados · +50 mil vendas", "NF-e verificada (nota fiscal)"]

# 09/12: Khadlaj Island (loja oficial JLD Magazine)
_ISL = _a("Khadlaj", "Island", "khadlaj_island", "Extrait de Parfum · 100 ml", "Abacaxi, coco e fava tonka.",
    "Abacaxi, íris, gengibre, cipreste, coco, notas amadeiradas, fava tonka, sândalo, âmbar, âmbar cinza",
    "Dia a dia, calor e encontros", "https://meli.la/2tPU3P5")
PERFUMES.append(_ISL); ARABES = list(ARABES) + ["Island"]; GENERO["Island"] = "masculino"
LEMBRA["Island"] = ("Lembra o", "Le Beau Le Parfum", "Jean Paul Gaultier")
VENDEDOR["Island"] = ("JLD Magazine", "oficial"); CONFIANCA["Island"] = ["Nota 4,8 · +100 vendidos", "Loja oficial JLD Magazine · +10 mil vendas", "NF-e verificada · enviado pelo Full"]

# 09/12: Khadlaj Island Dreams (Central dos Perfumes, MercadoLíder Platinum)
_ISD = _a("Khadlaj", "Island Dreams", "khadlaj_island_dreams", "Extrait de Parfum · 100 ml", "Gengibre, toranja e almíscar.",
    "Gengibre, bergamota, toranja, almíscar, ambroxan", "Dia a dia, trabalho e calor", "https://meli.la/1q5H4RR")
PERFUMES.append(_ISD); ARABES = list(ARABES) + ["Island Dreams"]; GENERO["Island Dreams"] = "masculino"
LEMBRA["Island Dreams"] = ("Lembra o", "Symphony", "Louis Vuitton")
CONFIANCA["Island Dreams"] = ["Nota 4,8 · +1.000 vendidos", "Central dos Perfumes · MercadoLíder Platinum · +10 mil vendas", "NF-e verificada · enviado pelo Full"]

# 23/12: Island Vanilla Dunes (aprovado pelo Caio). Notas do Fragrantica.
_IVD = _a("Khadlaj", "Island Vanilla Dunes", "khadlaj_island_vanilla_dunes", "Extrait de Parfum · 100 ml", "Baunilha, canela e pralinê.",
    "Baunilha, canela, cardamomo, bergamota, flor de laranjeira, madeira de guaiaco, pralinê, âmbar, almíscar",
    "Noite, encontros e dias frios", "https://meli.la/1mU6vL9")
_IVD["genero"] = "compartilhavel"; PERFUMES.append(_IVD); ARABES = list(ARABES) + ["Island Vanilla Dunes"]; GENERO["Island Vanilla Dunes"] = "compartilhavel"
CONFIANCA["Island Vanilla Dunes"] = ["Nota 4,9 · +500 vendidos", "VITORI · MercadoLíder Platinum · +10 mil vendas", "NF-e verificada (nota fiscal)"]

# Teste "Descubra seu perfume" (Caio 10/12): unissex aparecem para homem e mulher; referências = perfumes famosos
UNISSEX = {"Khamrah", "Khamrah Qahwa", "S*x on the Rocks", "Maktub Gold", "Maktub La Vie", "Effervescent", "Effervescent Summer",
           "Elliur", "Supremacy Collector's Edition", "Bossa", "CK One", "Philos Pura", "Opulent Dubai", "Island",
           "Island Dreams", "Island Vanilla Dunes", "Bade'e Al Oud Amethyst", "Bade'e Al Oud for Glory", "9pm Rebel", "Vulcan Feu", "Eclaire"}
REFS_FAMOSOS = [  # chave, nome, marca, perfumes do site que são ou lembram esse
    ("1-million", "1 Million", "Rabanne", ["1 Million", "1 Million Black", "1 Million Parfum", "1 Million Elixir", "1 Million Lucky", "1 Million Royal", "1 Million Golden Oud", "Million Gold", "Million Gold Elixir"]),
    ("invictus", "Invictus", "Rabanne", ["Invictus", "Invictus Parfum", "Invictus Elixir", "Invictus Victory", "Invictus Victory Absolu", "Hawas For Him"]),
    ("sauvage", "Sauvage", "Dior", ["Asad", "Asad Elixir", "Y", "Fakhar Black"]),
    ("bleu-de-chanel", "Bleu de Chanel", "Chanel", ["Nocturno Elixir"]),
    ("le-male", "Le Male", "Jean Paul Gaultier", ["Le Male", "Le Male Le Parfum", "Le Male Elixir", "The Kingdom", "9pm", "Attar Al Wesal"]),
    ("stronger-with-you", "Stronger With You", "Armani", ["Stronger With You", "Stronger With You Powerfully", "Stronger With You Intensely", "Stronger With You Parfum"]),
    ("aventus", "Aventus", "Creed", ["Club de Nuit Intense Man", "Glitch", "9pm Rebel"]),
    ("acqua-di-gio", "Acqua di Giò", "Armani", ["Acqua di Giò", "Acqua di Giò Profondo", "Acqua di Giò Profondo EDT"]),
    ("good-girl", "Good Girl", "Carolina Herrera", ["Good Girl", "Good Girl Jasmine Absolute", "Very Good Girl", "Very Good Girl Elixir", "Good Girl Blush", "Good Girl Blush Elixir"]),
    ("la-vie-est-belle", "La Vie Est Belle", "Lancôme", ["La Vie Est Belle"]),
    ("libre", "Libre", "Yves Saint Laurent", ["Libre"]),
    ("angel", "Angel", "Mugler", ["Angel"]),
]

PERFUMES = [p for p in PERFUMES if p["nome"] not in OCULTOS]  # vale também para os perfumes acrescentados depois

# 13/12: Coffee Woman Seduction (GLAMOURVARIEDADES, MercadoLíder · NF-e · Full)
_CWS = _a("O Boticário", "Coffee Woman Seduction", "coffee_woman_seduction", "Desodorante Colônia · 100 ml", "Doce, frutado e com café.",
    "Lichia, kiwi, marmelo, chocolate branco, cupcake, ameixa, jasmim, café, notas amadeiradas, almíscar, raiz de íris",
    "Noite, encontros e festas", "https://meli.la/2k1mJTc")
_CWS["genero"] = "feminino"
PERFUMES.append(_CWS); NACIONAIS = list(NACIONAIS) + ["Coffee Woman Seduction"]; GENERO["Coffee Woman Seduction"] = "feminino"
LEMBRA["Coffee Woman Seduction"] = ("Lembra o", "Fantasy", "Britney Spears")
VENDEDOR["Coffee Woman Seduction"] = ("GLAMOURVARIEDADES", "lider")
CONFIANCA["Coffee Woman Seduction"] = ["Nota 4,8 · +10 mil vendidos", "MercadoLíder GLAMOURVARIEDADES · +10 mil vendas", "NF-e verificada · enviado pelo Full"]

# 13/12: Essencial Sentir (loja oficial O Rei dos Catalogos)
_ESS = _a("Natura", "Essencial Sentir", "essencial_sentir", "Deo Parfum · 100 ml", "Amadeirado, sândalo e pimenta.",
    "Bergamota, lavanda, pimenta, patchouli, sândalo", "Dia a dia, trabalho e noite", "https://meli.la/2kVt2bq")
PERFUMES.append(_ESS); NACIONAIS = list(NACIONAIS) + ["Essencial Sentir"]; GENERO["Essencial Sentir"] = "masculino"
VENDEDOR["Essencial Sentir"] = ("O Rei dos Catalogos", "oficial")
CONFIANCA["Essencial Sentir"] = ["Nota 4,6 · +100 vendidos", "Loja oficial O Rei dos Catalogos · +50 mil vendas", "NF-e verificada · enviado pelo Full"]

# 13/12: Essencial Sentir Intenso (OUD, MercadoLíder Platinum)
_ESI = _a("Natura", "Essencial Sentir Intenso", "essencial_sentir_intenso", "Deo Parfum · 100 ml", "Âmbar, fava tonka e sândalo.",
    "Pimenta brasileira, groselha preta, bergamota, lavanda, pimenta rosa, lírio-do-vale, cardamomo, âmbar, fava tonka, almíscar, sândalo, patchouli",
    "Noite, encontros e dias frios", "https://meli.la/14LnzK4")
PERFUMES.append(_ESI); NACIONAIS = list(NACIONAIS) + ["Essencial Sentir Intenso"]; GENERO["Essencial Sentir Intenso"] = "masculino"
VENDEDOR["Essencial Sentir Intenso"] = ("OUD", "lider")
CONFIANCA["Essencial Sentir Intenso"] = ["Nota 4,6 · +100 vendidos", "OUD · MercadoLíder Platinum · +100 mil vendas", "Bom atendimento · entrega no prazo"]

# 14/12: links novos de lojas oficiais para Fakhar Black (Lipx), Qaed Al Fursan (KLASSEY) e Bade'e Al Oud for Glory (WATHIQ PARFUMS)
VENDEDOR["Fakhar Black"] = ("Lipx", "oficial")
CONFIANCA["Fakhar Black"] = ["Nota 4,8 · +5 mil vendidos", "Loja oficial Lipx · +100 mil vendas", "NF-e verificada (nota fiscal)"]
VENDEDOR["Qaed Al Fursan"] = ("KLASSEY", "oficial")
CONFIANCA["Qaed Al Fursan"] = ["Loja oficial KLASSEY · +50 mil vendas", "NF-e verificada (nota fiscal)"]
VENDEDOR["Bade'e Al Oud for Glory"] = ("WATHIQ PARFUMS", "oficial")
CONFIANCA["Bade'e Al Oud for Glory"] = ["Nota 4,7 · +10 mil vendidos", "Loja oficial WATHIQ PARFUMS · +100 mil vendas", "NF-e verificada (nota fiscal)"]

# 15/12: Bidaya na loja oficial KLASSEY (Blind Ecstasy, Ayat, Habibi Prince) e Voux Alma Verde (vitorperfumes, MercadoLíder +10 mil vendas, NF-e). Notas: Fragrantica.
_BE = _a("Bidaya Parfums", "Blind Ecstasy", "blind_ecstasy", "Eau de Parfum · 100 ml", "Conhaque, frutas vermelhas e madeiras.",
    "Frutas vermelhas, conhaque, toranja, bergamota, zimbro, sálvia-esclareia, cipreste, pimenta, gengibre, sândalo, baunilha, âmbar, almíscar, cedro, cardamomo, vetiver",
    "Noite, encontros e dias frios", "https://meli.la/1HRw4Zw")
_BE["genero"] = "compartilhavel"
_AY = _a("Bidaya Parfums", "Ayat", "ayat", "Eau de Parfum · 100 ml", "Rosa, hibisco e baunilha.",
    "Hibisco, hortelã-pimenta, groselha preta, rosa damascena, baunilha, canela, ambreta, âmbar, couro",
    "Encontros, noite e festas", "https://meli.la/1YBmWf6")
_AY["genero"] = "compartilhavel"
_HP = _a("Bidaya Parfums", "Habibi Prince", "habibi_prince", "Eau de Parfum · 100 ml", "Verde, aquático e tropical.",
    "Notas verdes, bergamota, hortelã, notas aquáticas, coco, figo, gengibre, pimenta-preta, canela, almíscar, sândalo, âmbar, vetiver, fava tonka",
    "Dia a dia, trabalho e calor", "https://meli.la/18FSjak")
_AV = _a("Paris Corner", "Voux Alma Verde", "alma_verde", "Eau de Parfum · 100 ml", "Cítrico, limpo e amadeirado.",
    "Aldeídos, bergamota, tangerina, sândalo, gengibre, almíscar branco, vetiver, âmbar",
    "Dia a dia, trabalho e calor", "https://meli.la/12gbXoj")
_AV["genero"] = "compartilhavel"
for _p in (_BE, _AY, _HP):  # _AV (Voux Alma Verde) pronto, fora até achar vendedor que entregue (15/12)
    PERFUMES.append(_p); GENERO[_p["nome"]] = _p["genero"]
ARABES = list(ARABES) + ["Blind Ecstasy", "Ayat", "Habibi Prince"]
for _n, _v in (("Blind Ecstasy", "+100 vendidos"), ("Ayat", "+1.000 vendidos"), ("Habibi Prince", "+500 vendidos")):
    VENDEDOR[_n] = ("KLASSEY", "oficial")
    CONFIANCA[_n] = [_v, "Loja oficial Bidaya (KLASSEY) · +50 mil vendas"]
VENDEDOR["Voux Alma Verde"] = ("vitorperfumes", "lider")
CONFIANCA["Voux Alma Verde"] = ["MercadoLíder vitorperfumes · +10 mil vendas", "NF-e verificada (nota fiscal)"]
LEMBRA["Voux Alma Verde"] = ("Lembra o", "Vibrato", "Sospiro")

# 19/12: importados novos, todos da loja oficial da marca (links de vendedor fixo, conferidos 19/12)
def _o(marca, nome, img, tipo, frase, notas, ocasiao, genero, links):
    IMGFILE_EXTRA[nome] = img
    return {"marca": marca, "nome": nome, "img": open(f"{DIR}/{img}_b64.txt").read(), "tipo": tipo, "frase": frase,
            "notas": notas, "ocasiao": ocasiao, "link": links[0][1], "links": links, "genero": genero}
_OFIC19 = [
    _o("Carolina Herrera", "La Bomba", "la_bomba", "Eau de Parfum · 30 ou 80 ml", "Pitaia, abacaxi e baunilha.",
       "Pitaia, abacaxi, mandarina amarela, jasmim-manga, peônia vermelha, flor de laranjeira, jasmim sambac, pomarose, baunilha, patchouli, fava tonka",
       "Dia a dia, festas e encontros", "feminino", [("80 ml", "https://meli.la/24nsDwp"), ("30 ml", "https://meli.la/2k5kG3w")]),
    _o("Carolina Herrera", "Very Good Girl", "very_good_girl", "Eau de Parfum · 30 ou 80 ml", "Lichia, rosa e baunilha.",
       "Lichia, groselha vermelha, rosa, baunilha, vetiver", "Dia a dia, encontros e festas", "feminino",
       [("80 ml", "https://meli.la/23TWzid"), ("30 ml", "https://meli.la/1s6q9gy")]),
    _o("Carolina Herrera", "Very Good Girl Elixir", "very_good_girl_elixir", "Eau de Parfum · 30 ou 50 ml", "Cereja preta, rosa e cacau.",
       "Cereja preta, amêndoa amarga, rosa, tuberosa, baunilha, cacau", "Noite, encontros e dias frios", "feminino",
       [("50 ml", "https://meli.la/1opbrRo"), ("30 ml", "https://meli.la/1kiwG5x")]),
    _o("Carolina Herrera", "Good Girl Blush", "good_girl_blush", "Eau de Parfum · 30 ou 150 ml", "Peônia, ylang e baunilha.",
       "Bergamota, amêndoa amarga, peônia, ylang-ylang, baunilha, cumarina", "Dia a dia, trabalho e calor", "feminino",
       [("150 ml", "https://meli.la/2EaXXYu"), ("30 ml", "https://meli.la/1GwwUvP")]),
    _o("Carolina Herrera", "Good Girl Blush Elixir", "good_girl_blush_elixir", "Eau de Parfum · 30 ou 80 ml", "Rosa, ylang e baunilha.",
       "Bergamota, mandarina, ylang-ylang, rosa, baunilha, patchouli", "Noite, encontros e dias frios", "feminino",
       [("80 ml", "https://meli.la/1KkoYxm"), ("30 ml", "https://meli.la/2gahZSu")]),
    _o("Carolina Herrera", "212 VIP Men", "212_vip_men", "Eau de Toilette · 100 ou 200 ml", "Maracujá, vodka e couro.",
       "Maracujá, lima, pimenta, gengibre, limão caviar, vodka, gin, hortelã, especiarias, âmbar, couro, notas amadeiradas",
       "Noite, festas e baladas", "masculino", [("200 ml", "https://meli.la/1fuaV8J"), ("100 ml", "https://meli.la/1di85mD")]),
    _o("Carolina Herrera", "212 VIP Black", "212_vip_black", "Eau de Parfum · 100 ou 200 ml", "Absinto, lavanda e baunilha negra.",
       "Absinto, anis, erva-doce, lavanda, casca de baunilha negra, almíscar", "Noite, festas e dias frios", "masculino",
       [("200 ml", "https://meli.la/142iuRi"), ("100 ml", "https://meli.la/26zmBvo")]),
    _o("Carolina Herrera", "Bad Boy", "bad_boy", "Eau de Toilette · 100 ou 150 ml", "Pimenta, cacau e fava tonka.",
       "Pimenta branca, bergamota, pimenta rosa, cedro, sálvia esclaréia, fava tonka, cacau", "Noite, encontros e trabalho", "masculino",
       [("150 ml", "https://meli.la/1CfbCnh"), ("100 ml", "https://meli.la/2Rcv9xA")]),
    _o("Carolina Herrera", "CH Men", "ch_men", "Eau de Toilette · 50 ou 200 ml", "Couro, açúcar e madeiras.",
       "Grama, bergamota, toranja, noz-moscada, violeta, açafrão, jasmim, açúcar, couro, baunilha, camurça, âmbar, sândalo, vetiver",
       "Trabalho, encontros e noite", "masculino", [("200 ml", "https://meli.la/2CWiK8Z"), ("50 ml", "https://meli.la/15vXRLs")]),
    _o("Rabanne", "Lady Million", "lady_million", "Eau de Parfum · 30 ou 80 ml", "Framboesa, mel e flores brancas.",
       "Framboesa, néroli, limão de Amalfi, jasmim, flor de laranjeira, gardênia, mel branco, patchouli, âmbar", "Noite, festas e encontros", "feminino",
       [("80 ml", "https://meli.la/2s1WFP7"), ("30 ml", "https://meli.la/2EejRWr")]),
    _o("Rabanne", "Invictus Elixir", "invictus_elixir", "Parfum · 50 ou 200 ml", "Sal, coco e baunilha.",
       "Notas minerais, sal, toranja, coco, lavanda, cipreste, baunilha, benjoim, cedro, musgo", "Noite, verão e encontros", "masculino",
       [("200 ml", "https://meli.la/341kfh6"), ("50 ml", "https://meli.la/1EisWty")]),
    _o("Giorgio Armani", "Sì", "si", "Eau de Parfum · 100 ml", "Cassis, rosa e baunilha.",
       "Cassis, rosa de maio, frésia, baunilha, patchouli, notas amadeiradas, ambroxan", "Trabalho, encontros e noite", "feminino",
       [("100 ml", "https://meli.la/14PqpG3")]),
    _o("Giorgio Armani", "My Way", "my_way", "Eau de Parfum · 30 ou 90 ml", "Flor de laranjeira e tuberosa.",
       "Flor de laranjeira, bergamota, tuberosa, jasmim indiano, baunilha de Madagascar, almíscar branco, cedro", "Dia a dia, trabalho e encontros", "feminino",
       [("90 ml", "https://meli.la/2QPpwuZ"), ("30 ml", "https://meli.la/24pswDv")]),
    _o("Giorgio Armani", "Power of You", "power_of_you_novo", "Eau de Parfum · 30 ou 90 ml", "Maracujá, jasmim-manga e baunilha.",
       "Maracujá, laranja amarga, limão, jasmim-manga, notas solares, baunilha de Madagascar, benjoim, ládano", "Dia a dia, encontros e calor", "feminino",
       [("90 ml", "https://meli.la/2aCbgsX"), ("30 ml", "https://meli.la/2WPhNkX")]),
    _o("Jean Paul Gaultier", "Scandal", "scandal_novo", "Eau de Parfum · 30 ou 80 ml", "Mel, laranja e caramelo.",
       "Laranja sanguínea, mandarina, mel, gardênia, flor de laranjeira, jasmim, pêssego, cera de abelha, caramelo, patchouli, alcaçuz",
       "Noite, festas e dias frios", "feminino", [("80 ml", "https://meli.la/1yQBptv"), ("30 ml", "https://meli.la/1W27awo")]),
    _o("Jean Paul Gaultier", "La Belle", "la_belle", "Eau de Parfum · 30 ou 100 ml", "Pera, baunilha e vetiver.",
       "Pera, bergamota, notas florais, couro, baunilha, vetiver, âmbar, almíscar", "Noite, encontros e dias frios", "feminino",
       [("100 ml", "https://meli.la/1Zw5onQ"), ("30 ml", "https://meli.la/2sesCnh")]),
    _o("Jean Paul Gaultier", "Le Male", "le_male", "Eau de Toilette · 75 ou 125 ml", "Lavanda, hortelã e baunilha.",
       "Lavanda, hortelã, cardamomo, bergamota, artemísia, canela, flor de laranjeira, alcarávia, baunilha, fava tonka, âmbar, sândalo, cedro",
       "Dia a dia, trabalho e encontros", "masculino", [("125 ml", "https://meli.la/1Jc8S4D"), ("75 ml", "https://meli.la/1UvHM1A")]),
    _o("Azzaro", "Chrome", "chrome", "Eau de Toilette · 100 ou 200 ml", "Cítrico, fresco e limpo.",
       "Limão, alecrim, bergamota, néroli, abacaxi, jasmim, musgo de carvalho, coentro, almíscar, cedro, sândalo, cardamomo, pau-rosa, fava tonka",
       "Dia a dia, trabalho e calor", "masculino", [("200 ml", "https://meli.la/21zBmHt"), ("100 ml", "https://meli.la/2P53aPb")]),
    _o("Azzaro", "Forever Wanted Elixir", "forever_wanted_elixir", "Parfum · 50 ou 100 ml", "Framboesa, lavanda e couro.",
       "Framboesa, mandarina verde, bergamota, cardamomo, lavanda, sálvia esclaréia, couro, madeiras, vetiver", "Noite, encontros e dias frios", "masculino",
       [("100 ml", "https://meli.la/2ARMs8Q"), ("50 ml", "https://meli.la/29LU2SA")]),
    _o("Lancôme", "Idôle", "idole_novo", "Eau de Parfum · 25, 50 ou 100 ml", "Rosa, jasmim e almíscar limpo.",
       "Pera, bergamota, pimenta rosa, rosa, jasmim, almíscar branco, baunilha, patchouli, cedro", "Dia a dia, trabalho e encontros", "feminino",
       [("100 ml", "https://meli.la/1HP4Gig"), ("50 ml", "https://meli.la/1hGCnyc"), ("25 ml", "https://meli.la/1t1qtMD")]),
]
PERFUMES.extend(_OFIC19)
DESIGNERS = list(DESIGNERS) + [_x["nome"] for _x in _OFIC19]
for _x in _OFIC19:
    GENERO[_x["nome"]] = _x["genero"]
    VENDEDOR[_x["nome"]] = ({"Giorgio Armani": "Armani Beauty"}.get(_x["marca"], _x["marca"]), "oficial")
    CONFIANCA[_x["nome"]] = ["Loja oficial " + {"Giorgio Armani": "Armani Beauty"}.get(_x["marca"], _x["marca"]) + " no Mercado Livre", "NF-e e garantia da marca"]
LEMBRA["Hawas For Him"] = ("Lembra o", "Invictus", "Rabanne")  # Fragrantica: Invictus 1º (19/12)
LEMBRA.pop("Qaed Al Fursan", None)  # Fragrantica: Aventus só em 14º (19/12)


# 29/12: femininos novos (aprovados pelo Caio). Notas: Fragrantica. Links abertos e vendedor conferido em 29/12.
def _f(marca, nome, img, tipo, frase, notas, ocasiao, link, vend, conf):
    x = _a(marca, nome, img, tipo, frase, notas, ocasiao, link)
    x["genero"] = "feminino"; GENERO[nome] = "feminino"
    VENDEDOR[nome] = (vend, "oficial"); CONFIANCA[nome] = [c for c in conf if c] + ["NF-e verificada (nota fiscal)"]
    return x
_EDP = "Eau de Parfum · 100 ml"
_FEM_AR = [
    _f("Lattafa", "Yara Tous", "yara_tous", _EDP, "Manga, coco e maracujá.",
       "Manga, coco, maracujá, jasmim, flor de laranjeira, heliotrópio, baunilha, almíscar, cashmeran",
       "Dia a dia, verão e praia", "https://meli.la/2NieG6T", "Lipx", ["Nota 4,8 · +1.000 vendidos", "Loja oficial Lipx · +250 mil vendas"]),
    _f("Al Wataniah", "Ameerati", "ameerati", _EDP, "Almíscar, verde e cítrico.",
       "Almíscar, notas verdes, cítricos, notas herbais, notas amadeiradas, notas atalcadas, notas especiadas",
       "Dia a dia, trabalho e passeios", "https://meli.la/2vEjTFU", "WATHIQ PARFUMS", ["Nota 4,8 · +10 mil vendidos", "Loja oficial WATHIQ PARFUMS · +100 mil vendas"]),
    _f("Lattafa", "Sakeena", "sakeena", _EDP, "Maracujá, framboesa e pralinê.",
       "Maracujá, notas ozônicas, mandarina, framboesa, rosa, flor de laranjeira, sal marinho, toffee, pralinê, baunilha, almíscar",
       "Noite, encontros e festas", "https://meli.la/1a1MYdo", "Lipx", ["Nota 4,7 · +5 mil vendidos", "Loja oficial Lipx · +250 mil vendas"]),
    _f("Al Wataniah", "Sabah Al Ward Garden of Eden", "sabah_garden", _EDP, "Floral, aquático e fresco.",
       "Lótus azul, notas aquáticas, bergamota, notas frutadas, mandarina, lírio, íris, jasmim, jasmim-manga, baunilha, âmbar, sândalo, almíscar",
       "Dia a dia, trabalho e calor", "https://meli.la/1VYpNC1", "Lipx", ["Nota 4,8 · +1.000 vendidos", "Loja oficial Lipx · +250 mil vendas"]),
    _f("Lattafa", "Mayar Natural Intense", "mayar_natural", _EDP, "Figo, melão e água de coco.",
       "Tangerina verde, figo, melão, água de coco, lótus, lírio-d'água, jasmim, almíscar, ambroxan, baunilha, sândalo",
       "Dia a dia, trabalho e calor", "https://meli.la/33Bauy9", "GRIFES & ESTILO", ["Loja oficial GRIFES & ESTILO · +10 mil vendas"]),
    _f("Lattafa", "Victoria", "victoria", _EDP, "Torta de limão com merengue.",
       "Torta de limão com merengue, néroli, baunilha",
       "Dia a dia, encontros e passeios", "https://meli.la/15UvE3S", "WATHIQ PARFUMS", ["Nota 5,0 · +100 vendidos", "Loja oficial WATHIQ PARFUMS · +100 mil vendas"]),
    _f("Maison Alhambra", "Delilah Blanc", "delilah_blanc", _EDP, "Pêssego branco e bergamota.",
       "Bergamota, pêssego branco, mandarina, flor de laranjeira, vetiver, almíscar, baunilha",
       "Dia a dia, trabalho e calor", "https://meli.la/2ebM96V", "Mm Santos", ["Loja oficial Mm Santos · +10 mil vendas"]),
    _f("Al Wataniah", "Watani Purple Intense", "watani_purple", _EDP, "Frutas tropicais, doce e floral.",
       "Frutas tropicais, notas herbais, notas doces, notas florais, almíscar, âmbar",
       "Noite, encontros e eventos", "https://meli.la/23GZ6HR", "WATHIQ PARFUMS", ["Nota 4,7 · +5 mil vendidos", "Loja oficial WATHIQ PARFUMS · +100 mil vendas"]),
    _f("Lattafa", "Bade'e Al Oud Noble Blush", "noble_blush", _EDP, "Leite de rosas, merengue e amêndoa.",
       "Leite de rosas, merengue, amêndoa, baunilha, almíscar, sândalo",
       "Dia a dia, encontros e noite", "https://meli.la/2yYWFEf", "WATHIQ PARFUMS", ["Nota 4,8 · +5 mil vendidos", "Loja oficial WATHIQ PARFUMS · +100 mil vendas"]),
]
_FEM_NA = [
    _f("O Boticário", "Floratta Red", "floratta_red", "Desodorante Colônia · 75 ml", "Maçã, frutas vermelhas e flores.",
       "Bagas vermelhas, maçã, laranja, flor de laranjeira, tuberosa, violeta, lótus, chocolate amargo, âmbar, almíscar, sândalo, cedro",
       "Dia a dia, trabalho e encontros", "https://meli.la/22yAndm", "ALTIVEZ COSMÉTICOS", ["Nota 4,9 · +50 mil vendidos", "Loja oficial ALTIVEZ COSMÉTICOS · +100 mil vendas"]),
    _f("O Boticário", "Floratta Flores Secretas", "floratta_flores", "Desodorante Colônia · 75 ml", "Figo, frésia e framboesa.",
       "Figo, toranja, laranja, maçã vermelha, frésia, flor de figueira, madeira de cashmere, cedro, framboesa, pêssego, almíscar, âmbar",
       "Dia a dia, trabalho e passeios", "https://meli.la/1NsfopL", "Clube Rosa", ["Nota 5,0 · +100 vendidos", "Loja oficial Clube Rosa · +100 mil vendas"]),
    _f("Natura", "Luna Força", "luna_forca", "Desodorante Colônia · 75 ml", "Frutas, flores brancas e baunilha.",
       "Ameixa, pimenta rosa, pêssego, framboesa, pera, maçã, paramela, flor de laranjeira, jasmim sambac, heliotrópio, gardênia, baunilha, âmbar, patchouli, benjoim, sândalo",
       "Dia a dia, trabalho e encontros", "https://meli.la/2JAAxSK", "Natura", ["Nota 4,9 · +5 mil vendidos", "Loja oficial Natura · +1 milhão de vendas"]),
    _f("Natura", "Kaiak Ultra Feminino", "kaiak_ultra_f", "Desodorante Colônia · 100 ml", "Aquoso, cítrico e limpo.",
       "Notas aquosas, cítricos, anis, bergamota, aldeídos, lavanda, jasmim, rosa, violeta, almíscar, cashmeran, cedro, musgo, âmbar, sândalo",
       "Dia a dia, trabalho e calor", "https://meli.la/2Yv4rRD", "Natura", ["Nota 4,8 · +1.000 vendidos", "Loja oficial Natura · +1 milhão de vendas"]),
    _f("Natura", "Una Brilho", "una_brilho", "Deo Parfum · 75 ml", "Priprioca, flores brancas e cumarina.",
       "Pimenta rosa, priprioca, flores brancas, cumarina, âmbar",
       "Noite, encontros e festas", "https://meli.la/2DTtWKx", "Natura", ["Nota 4,9 · +10 mil vendidos", "Loja oficial Natura · +1 milhão de vendas"]),
    _f("WePink", "Obsessed", "obsessed", "Desodorante Colônia · 100 ml", "Cereja, mel e caramelo.",
       "Laranja sanguínea, cereja, mandarina, mel, gardênia, flor de laranjeira, pêssego, jasmim, ylang-ylang, caramelo, baunilha, patchouli, almíscar, cedro",
       "Noite, festas e baladas", "https://meli.la/2PbAW8r", "Donzelas", ["Nota 4,8 · +10 mil vendidos", "Loja oficial Donzelas · +10 mil vendas"]),
]
_FEM_IM = [
    _f("Dolce & Gabbana", "Light Blue", "light_blue", "Eau de Toilette · 100 ml", "Limão siciliano, maçã e bambu.",
       "Limão siciliano, maçã Granny Smith, cedro, campânula, jasmim, bambu, rosa, almíscar, âmbar",
       "Dia a dia, trabalho e calor", "https://meli.la/1Sj9agJ", "Rocha Importados", ["Nota 4,9 · +1.000 vendidos", "Loja oficial Rocha Importados · +50 mil vendas"]),
]
PERFUMES.extend(_FEM_AR + _FEM_NA + _FEM_IM)
ARABES = list(ARABES) + [_x["nome"] for _x in _FEM_AR]
NACIONAIS = list(NACIONAIS) + [_x["nome"] for _x in _FEM_NA]
DESIGNERS = list(DESIGNERS) + [_x["nome"] for _x in _FEM_IM]
UNISSEX |= {"Ameerati", "Victoria"}  # compartilháveis no Fragrantica
PRINCIPAL_EXTRA.update({"Yara": "gourmand", "Yara Tous": "gourmand", "Ameerati": "aromatico", "Sakeena": "gourmand", "Sabah Al Ward Garden of Eden": "aquatico",
                        "Mayar Natural Intense": "aquatico", "Victoria": "gourmand", "Delilah Blanc": "citrico", "Watani Purple Intense": "floral",
                        "Bade'e Al Oud Noble Blush": "gourmand", "Floratta Red": "floral", "Floratta Flores Secretas": "floral", "Luna Força": "floral",
                        "Kaiak Ultra Feminino": "aquatico", "Una Brilho": "oriental", "Obsessed": "gourmand", "Light Blue": "citrico"})
# Yara (RVIMPORTADORA, MercadoLíder) e Fakhar Rose (loja oficial Lipx) voltam em 29/12
VENDEDOR["Yara"] = ("RVIMPORTADORA", "lider")
CONFIANCA["Yara"] = ["+5 mil vendidos", "MercadoLíder RVIMPORTADORA · +10 mil vendas", "NF-e verificada (nota fiscal)"]
CONFIANCA["Fakhar Rose"] = ["Nota 4,8 · +1.000 vendidos", "Loja oficial Lipx · +100 mil vendas", "NF-e verificada (nota fiscal)"]


# 29/12: originais de loja oficial (fotos mandadas pelo Caio, aprovados por ele). Notas: Fragrantica. Links abertos e vendedor conferido.
_KAS = ["Loja oficial Kassio Perfumaria · +10 mil vendas"]
_FOTOS29 = [
    _o("Versace", "Dylan Blue Pour Femme", "dylan_blue_f", "Eau de Parfum · 30 ou 100 ml", "Maçã verde, groselha preta e rosa.",
       "Maçã Granny Smith, groselha preta, trevo-branco, myosotis, shissô, pêssego, petalia, rosa, rosa mosqueta, jasmim, almíscar, madeiras brancas, patchouli, styrax",
       "Dia a dia, trabalho e encontros", "feminino", [("100 ml", "https://meli.la/1eBBWVY"), ("30 ml", "https://meli.la/1iF8nYk")]),
    _o("Versace", "Crystal Emerald", "crystal_emerald", "Eau de Parfum · 30 ou 50 ml", "Pêssego, framboesa e fava tonka.",
       "Bergamota, pêssego, pimenta rosa, botão de rosa, sorbet, jasmim, framboesa, almíscar branco, incenso, fava tonka",
       "Dia a dia, encontros e passeios", "feminino", [("50 ml", "https://meli.la/1Zo7R4W"), ("30 ml", "https://meli.la/1xv8Knu")]),
    _o("Hermès", "Terre d'Hermès", "terre_hermes", "Eau de Toilette · 50 ou 100 ml", "Laranja, pimenta e vetiver.",
       "Laranja, toranja, pimenta, pelargônio, sílex, vetiver, cedro, patchouli, benjoim",
       "Trabalho, dia a dia e encontros", "masculino", [("100 ml", "https://meli.la/1TyyCkG"), ("50 ml", "https://meli.la/1yCEwQf")]),
    _o("Hermès", "Barénia", "barenia", "Eau de Parfum · 30 ou 100 ml", "Bergamota, lírio e patchouli.",
       "Fruta do milagre, bergamota, lírio-do-brejo, patchouli, akigalawood, carvalho",
       "Trabalho, encontros e eventos", "feminino", [("100 ml", "https://meli.la/2GsexSm"), ("30 ml", "https://meli.la/1uYE6xu")]),
    _o("Hermès", "Barénia Intense", "barenia_intense", "Eau de Parfum Intense · 30 ml", "Couro, patchouli e carvalho.",
       "Patchouli, couro, carvalho, lírio-do-brejo",
       "Noite, encontros e dias frios", "feminino", [("30 ml", "https://meli.la/17FMYMk")]),
    _o("Hermès", "Barénia Pleine Fleur", "barenia_pleine", "Eau de Parfum · 100 ml", "Flor de laranjeira, lírio e patchouli.",
       "Fruta do milagre, patchouli, lírio branco, flor de laranjeira",
       "Dia a dia, trabalho e eventos", "feminino", [("100 ml", "https://meli.la/2QtBFGJ")]),
]
PERFUMES.extend(_FOTOS29)
DESIGNERS = list(DESIGNERS) + [_x["nome"] for _x in _FOTOS29]
_CONF29 = {"Dylan Blue Pour Femme": ("Bagatelle Perfumaria", ["Nota 5,0 no 100 ml · 4,5 no 30 ml", "Loja oficial Bagatelle Perfumaria · +50 mil vendas"]),
           "Crystal Emerald": ("Auma Perfumaria", ["Nota 4,9 no 50 ml · 4,8 no 30 ml", "Loja oficial Auma Perfumaria · +10 mil vendas"]),
           "Barénia Intense": ("Fran Makes", ["Nota 4,6", "Loja oficial Fran Makes · +1.000 vendas"])}
for _x in _FOTOS29:
    _v, _c = _CONF29.get(_x["nome"], ("Kassio Perfumaria", _KAS))
    GENERO[_x["nome"]] = _x["genero"]; VENDEDOR[_x["nome"]] = (_v, "oficial")
    CONFIANCA[_x["nome"]] = list(_c) + ["NF-e verificada (nota fiscal)"]
PRINCIPAL_EXTRA.update({"Dylan Blue Pour Femme": "floral", "Crystal Emerald": "floral", "Terre d'Hermès": "amadeirado",
                        "Barénia": "amadeirado", "Barénia Intense": "amadeirado", "Barénia Pleine Fleur": "floral"})


cards = []
for p in PERFUMES:
    g = p.get("genero") or GENERO[p["nome"]]
    hot = f'<span class="hot">🔥 {DESTAQUE[p["nome"]]}</span>' if p["nome"] in DESTAQUE else ""
    off = OFERTAS.get(p["nome"])
    if off:
        hot = f'<span class="off">-{off}% OFF</span>' + hot
    vhtml = ""
    if p["nome"] in VENDEDOR:
        vn, vt = VENDEDOR[p["nome"]]
        vn = vn.replace("&", "&amp;")
        selo = f' <span class="selo s-{vt}">{SELO[vt]}</span>' if vt else ""
        vhtml = f'<p class="vend">Vendido por <b>{vn}</b>{selo}</p>'
        if p["nome"] in CONFIANCA:
            chips_ = "".join(f"<li>{c}</li>" for c in CONFIANCA[p["nome"]])
            vhtml += f'<ul class="trust">{chips_}</ul>'
    elif p["nome"] in CONFIANCA:
        vhtml = '<ul class="trust">' + "".join(f"<li>{c}</li>" for c in CONFIANCA[p["nome"]]) + "</ul>"
    if p.get("links"):
        btns = '<div class="btns">' + "".join(
            f'<a class="btn{" alt" if i else ""}" href="{u}" target="_blank" rel="noopener sponsored">Comprar {lb}</a>'
            for i, (lb, u) in enumerate(p["links"])) + "</div>"
    else:
        btns = f'<a class="btn" href="{p["link"]}" target="_blank" rel="noopener sponsored">Ver preço e comprar</a>'
    ins = INSPIRADO.get(p["nome"])
    lem = ins or LEMBRA.get(p["nome"])
    ihtml = f'<p class="insp">✦ {lem[0]} <b>{lem[1]}</b>, da {lem[2]}</p>' if lem else ""
    arabe = 1 if p["nome"] in ARABES else 0
    cards.append(f"""
    <li class="card" data-genero="{g}" data-oferta="{off or 0}" data-arabe="{arabe}" data-nicho="{1 if ins else 0}">
      <img class="thumb" src="data:image/jpeg;base64,{p['img']}" alt="Frasco do {p['nome']}" width="150" height="180">
      <div class="info">
        <div class="tags"><span class="genero g-{g}">{ROTULO[g]}</span>{hot}</div>
        <p class="marca">{p['marca']} · {p['tipo']}</p>
        <h2>{p['nome']}</h2>
        {ihtml}
        <p class="frase">{p['frase']}</p>
        <dl>
          <div><dt>Notas</dt><dd>{p['notas']}</dd></div>
          <div><dt>Ideal para</dt><dd>{p['ocasiao']}</dd></div>
        </dl>
        {vhtml}
        {btns}
      </div>
    </li>""")

html = f"""<title>C&amp;B Parfums Links</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;1,400&family=Inter:wght@400;500;600&display=swap">
<style>
/* Layout: uma coluna estreita como cartão de visita da marca; tema único creme e marrom (identidade da C&B) */
:root {{
  --bg: #EADFCF;
  --card: #F3ECE2;
  --ink: #4A2C20;
  --sub: #8C6854;
  --gold: #966A2E;
  --gold-l: #D6B070;
  --line: #CDBCA6;
  --serif: "Lora", Georgia, "Times New Roman", serif;
  --sans: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  color-scheme: light;
}}
body {{ background: var(--bg); color: var(--ink); font-family: var(--sans); }}
.wrap {{
  max-width: 520px; margin: 0 auto;
  padding-block: 40px 48px;
  padding-left: max(16px, env(safe-area-inset-left, 0px));
  padding-right: max(16px, env(safe-area-inset-right, 0px));
  display: grid; gap: 28px;
}}
header {{ text-align: center; display: grid; gap: 10px; justify-items: center; }}
.logo {{
  width: 104px; height: 104px; border-radius: 50%;
  background: var(--ink); display: grid; place-items: center;
  box-shadow: inset 0 0 0 4px var(--ink), inset 0 0 0 5px var(--gold-l);
}}
.logo span {{ font-family: var(--serif); color: var(--card); font-size: 36px; letter-spacing: 1px; }}
.logo em {{ font-style: italic; color: var(--gold-l); font-size: 24px; }}
h1 {{ font-family: var(--serif); font-weight: 500; font-size: 30px; margin: 4px 0 0; text-wrap: balance; }}
.tag {{ margin: 0; color: var(--sub); font-size: 15px; }}
.eyebrow {{
  margin: 0; font-size: 12px; font-weight: 600; letter-spacing: .22em;
  text-transform: uppercase; color: var(--gold);
  display: flex; align-items: center; gap: 12px;
}}
.eyebrow::after {{ content: ""; flex: 1; height: 1px; background: var(--line); }}
ul {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 16px; }}
.card {{
  background: var(--card); border-radius: 18px; padding: 16px;
  display: grid; grid-template-columns: 112px 1fr; gap: 16px; align-items: center;
}}
.thumb {{ width: 112px; height: auto; border-radius: 12px; }}
.info {{ min-width: 0; display: grid; gap: 6px; }}
.marca {{ margin: 0; font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--sub); }}
h2 {{ margin: 0; font-family: var(--serif); font-weight: 500; font-size: 24px; }}
.frase {{ margin: 0; font-family: var(--serif); font-style: italic; color: var(--gold); font-size: 15px; }}
dl {{ margin: 4px 0 6px; display: grid; gap: 4px; font-size: 13px; }}
dl div {{ display: flex; gap: 6px; flex-wrap: wrap; }}
dt {{ font-weight: 600; color: var(--sub); }}
dd {{ margin: 0; }}
.btn {{
  justify-self: start; text-decoration: none;
  background: var(--ink); color: var(--card);
  font-weight: 600; font-size: 14px;
  padding: 11px 18px; border-radius: 999px;
  transition: background .15s;
}}
.btn:hover {{ background: var(--gold); }}
.btns {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.btn.alt {{ background: transparent; color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--ink); }}
.btn.alt:hover {{ background: var(--gold); color: var(--card); box-shadow: none; }}
.btn:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 3px; }}
.genero {{
  justify-self: start; font-size: 11px; font-weight: 600; letter-spacing: .06em;
  padding: 4px 10px; border-radius: 999px;
}}
.g-masculino {{ background: var(--ink); color: var(--card); }}
.g-feminino {{ background: var(--gold-l); color: var(--ink); }}
.g-compartilhavel {{ background: transparent; color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--ink); }}
.filtros {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.filtros button {{
  font: inherit; font-size: 13px; font-weight: 600; cursor: pointer;
  padding: 8px 14px; border-radius: 999px; border: 0;
  background: var(--card); color: var(--ink);
  box-shadow: inset 0 0 0 1px var(--line);
}}
.filtros button[aria-pressed="true"] {{ background: var(--ink); color: var(--card); box-shadow: none; }}
.filtros button:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; }}
.vazio {{ margin: 0; text-align: center; color: var(--sub); font-size: 14px; }}
.vend {{ margin: 0 0 4px; font-size: 12px; color: var(--sub); display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }}
.vend b {{ color: var(--ink); font-weight: 600; }}
.selo {{ font-size: 10px; font-weight: 600; letter-spacing: .04em; padding: 2px 8px; border-radius: 999px; }}
.s-oficial {{ background: var(--ink); color: var(--card); }}
.s-lider {{ box-shadow: inset 0 0 0 1px var(--gold); color: var(--gold); }}
.trust {{ list-style: none; margin: 0 0 6px; padding: 0; display: flex; flex-wrap: wrap; gap: 4px; }}
.trust li {{ font-size: 10.5px; padding: 2px 8px; border-radius: 999px; background: var(--bg); color: var(--ink); }}
.trust li::before {{ content: "✓ "; color: var(--gold); font-weight: 700; }}
.garantia {{ background: var(--card); border-radius: 18px; padding: 16px 18px; display: grid; gap: 6px; }}
.garantia h3 {{ margin: 0; font-family: var(--serif); font-weight: 500; font-size: 19px; }}
.garantia ul {{ margin: 0; padding-left: 18px; display: grid; gap: 4px; font-size: 13px; color: var(--ink); line-height: 1.45; }}
.tags {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.off {{ font-size: 11px; font-weight: 700; padding: 4px 10px; border-radius: 999px; background: #F0C04E; color: #341E15; }}
.insp {{ margin: 0; font-size: 13px; color: var(--gold); }}
.insp b {{ font-weight: 600; }}
.nota-of {{ margin: 0; font-size: 12px; color: var(--sub); }}
.hot {{ font-size: 11px; font-weight: 600; padding: 4px 10px; border-radius: 999px; background: var(--gold); color: var(--card); }}
.wpp {{ display: inline-flex; align-items: center; gap: 10px; margin-top: 14px; padding: 12px 20px; border-radius: 999px; background: var(--ink); color: var(--card); font: 600 15px/1.2 inherit; text-decoration: none; }}
.wpp:hover {{ background: var(--gold); }}
.aviso {{ margin: 0; text-align: center; font-size: 12px; color: var(--sub); line-height: 1.5; }}
@media (max-width: 380px) {{
  .card {{ grid-template-columns: 1fr; justify-items: center; text-align: center; }}
  .btn, .genero {{ justify-self: center; }}
  dl div, .vend, .trust, .tags, .btns {{ justify-content: center; }}
}}
@media (prefers-reduced-motion: reduce) {{ .btn {{ transition: none; }} }}
</style>

<main class="wrap">
  <header>
    <div class="logo" aria-hidden="true"><span>C<em>&amp;</em>B</span></div>
    <h1>C&amp;B Parfums</h1>
    <p class="tag">Perfumes originais com desconto, de lojas confiáveis do Mercado Livre.</p>
    <a class="wpp" href="https://whatsapp.com/channel/0029Vb9XDcrLY6d2NzUaLu0r" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2s.2-1.1.1-1.2-.2-.2-.4-.3z"/></svg>
      <span>Receba as ofertas no WhatsApp</span>
    </a>
  </header>

  <section style="display:grid;gap:16px">
    <p class="eyebrow">Perfumes</p>
    <div class="filtros" role="group" aria-label="Filtrar perfumes">
      <button type="button" id="f-todos" data-f="todos" aria-pressed="true">Todos</button>
      {BTN_OF}
      <button type="button" id="f-masculino" data-f="masculino" aria-pressed="false">Masculino</button>
      <button type="button" id="f-feminino" data-f="feminino" aria-pressed="false">Feminino</button>
      <button type="button" id="f-compartilhavel" data-f="compartilhavel" aria-pressed="false">Compartilhável</button>
      <button type="button" id="f-arabes" data-f="arabes" aria-pressed="false">Árabes</button>
      <button type="button" id="f-nicho" data-f="nicho" aria-pressed="false">Inspirados em nicho</button>
    </div>
    <p class="nota-of" id="nota-of" hidden>Descontos conferidos em 27/12 no Mercado Livre. Podem mudar a qualquer momento.</p>
    <ul id="lista">{''.join(cards)}
    </ul>
    <p class="vazio" id="vazio" hidden>Nenhum perfume nessa categoria ainda.</p>
  </section>
  <script>
  (function () {{
    var botoes = document.querySelectorAll(".filtros button");
    var cards = document.querySelectorAll("#lista .card");
    var vazio = document.getElementById("vazio");
    var lista = document.getElementById("lista");
    var ordem = Array.prototype.slice.call(cards);
    var notaOf = document.getElementById("nota-of");
    botoes.forEach(function (b) {{
      b.addEventListener("click", function () {{
        var f = b.getAttribute("data-f");
        botoes.forEach(function (x) {{ x.setAttribute("aria-pressed", x === b ? "true" : "false"); }});
        var n = 0;
        cards.forEach(function (c) {{
          var ok;
          if (f === "todos") ok = true;
          else if (f === "ofertas") ok = c.getAttribute("data-oferta") !== "0";
          else if (f === "arabes") ok = c.getAttribute("data-arabe") === "1";
          else if (f === "nicho") ok = c.getAttribute("data-nicho") === "1";
          else ok = c.getAttribute("data-genero") === f;
          c.hidden = !ok;
          if (ok) n++;
        }});
        vazio.hidden = n > 0;
        notaOf.hidden = f !== "ofertas";
        if (f === "ofertas") {{
          Array.prototype.slice.call(cards)
            .sort(function (a, b) {{ return b.getAttribute("data-oferta") - a.getAttribute("data-oferta"); }})
            .forEach(function (c) {{ lista.appendChild(c); }});
        }} else {{
          ordem.forEach(function (c) {{ lista.appendChild(c); }});
        }}
      }});
    }});
    var h = location.hash.replace("#", "");
    var alvo = h ? document.querySelector('.filtros button[data-f="' + h + '"]') : null;
    if (alvo) {{
      alvo.click();
      document.querySelector(".filtros").scrollIntoView();
    }} else if (Date.now() < Date.UTC(2026, 10, 30, 3)) {{
      var bo = document.getElementById("f-ofertas"); if (bo) bo.click();
    }}
  }})();
  </script>

  <section class="garantia">
    <h3>Compra segura</h3>
    <ul>
      <li>Todos os links levam para o <b>Mercado Livre</b>: você paga lá, não aqui.</li>
      <li>Pela <b>Compra Garantida</b> do Mercado Livre, se o produto não chegar ou vier diferente do anúncio, você pode pedir o dinheiro de volta.</li>
      <li>Escolhemos lojas oficiais ou vendedores com boa reputação e nota fiscal.</li>
      <li>Ao receber, confira se o código de lote da caixa é igual ao do frasco.</li>
    </ul>
  </section>

  <p class="aviso">Links de afiliado: podemos ganhar uma comissão nas compras feitas por eles, sem custo extra para você.</p>
</main>
"""
open(f"{DIR}/cb_links.html", "w").write(html)
print("ok")
