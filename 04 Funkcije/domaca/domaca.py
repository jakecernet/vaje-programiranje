datoteka = open("zapisnik.txt", encoding="utf-8")

izdelki = {}

for vrstica in datoteka:
    vrstica = vrstica.strip().split(",")

    ime = vrstica[0]
    cena = int(vrstica[2])

    if ime in izdelki:
        izdelki[ime]["cene"].append(cena)
        izdelki[ime]["višanja"] = cena - izdelki[ime]["cene"][-7:][0]
    else:
        izdelki[ime] = {"cene": [cena], "višanja": 0}

for ime, podatki in izdelki.items():
    print(f"{ime}  -  {podatki['višanja']}")
