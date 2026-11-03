# Izpiši imena vseh postaj in datume najstarejše meritev z vsake od njih. 
# (Datumi so nizi, ki jih lahko primerjaš po abecedi; ker so oblike leto-mesec-dan, 
# so starejši datumi prej po abecednem redu.) 
# Odgovor: Murska Sobota - 1961-01-01, Črnomelj - 1989-01-01, Maribor - 1977-01-01, Brnik - 1964-01-01, Lisca - 1985-01-01, ...

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

postaje = {}

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")
    ime_postaje = podatki[0]
    datum_meritve = podatki[1]

    if ime_postaje not in postaje:
        postaje[ime_postaje] = datum_meritve
    else:
        if datum_meritve < postaje[ime_postaje]:
            postaje[ime_postaje] = datum_meritve

for ime_postaje, datum_meritve in postaje.items():
    print(f"{ime_postaje} - {datum_meritve}")