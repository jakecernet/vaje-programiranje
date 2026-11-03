datoteka = open("zapisnik.txt", encoding="utf-8")

predmeti = {}
nadrazji_predmet = [None, None, 0]
najvec_ponudb = [None, 0]

for vrstica in datoteka:
    ime, kupec, cena = vrstica.strip().split(",")
    cena = int(cena)

    if ime not in predmeti:
        predmeti[ime] = {"kupec": kupec, "cena": cena, "ponudbe": 1}
    else:
        predmeti[ime]["cena"] = cena
        predmeti[ime]["kupec"] = kupec
        predmeti[ime]["ponudbe"] += 1

    if cena > nadrazji_predmet[2]:
        nadrazji_predmet = [ime, kupec, cena]

    if predmeti[ime]["ponudbe"] > najvec_ponudb[1]:
        najvec_ponudb = [ime, predmeti[ime]["ponudbe"]]

print("nadrazji predmet", nadrazji_predmet[0], "je dosegel ceno", nadrazji_predmet[2], ", kupil pa ga je", nadrazji_predmet[1], "\n")

print("koncne cene posameznih predmetov:")
for ime, podatki in predmeti.items():
    print(ime, "-", podatki["cena"])
print()

print("stevilo ponudb za posamezne predmete:")
for ime, podatki in predmeti.items():
    print(ime, "-", podatki["ponudbe"])
print()

print("predmet z največ ponudbami je", najvec_ponudb[0], "s", najvec_ponudb[1], "ponudbami")