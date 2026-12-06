# Perfumes em teste: só entram na prévia (/novo/).
PERFUMES = list(PERFUMES) + [{
    "marca": "Emporio Armani", "nome": "Stronger With You Intensely", "img": open(f"{DIR}/swy_intensely_b64.txt").read(),
    "tipo": "Eau de Parfum · 50 ml",
    "frase": "Doce, quente e envolvente.",
    "notas": "Pimenta rosa, zimbro, violeta, toffee, canela, lavanda, sálvia, baunilha, âmbar, fava tonka, camurça",
    "ocasiao": "Noite, encontros e dias frios",
    "links": [],
    "genero": "masculino",
}]
DESIGNERS = list(DESIGNERS) + ["Stronger With You Intensely"]
GENERO["Stronger With You Intensely"] = "masculino"
PRINCIPAL_EXTRA = dict(globals().get("PRINCIPAL_EXTRA", {}), **{"Stronger With You Intensely": "gourmand"})
