# Za vsako postajo zapiši največjo zabeleženo razliko med najnižjo in najvišjo temperaturo v istem dnevu. 
# (Obstaja, na primer, kraj, v katerem se je v enem dnevu temperatura vzpela z -26 na 6. 
# Mogoče te zanima tudi, kateri in kdaj?) 
# Odgovor: Murska Sobota 29, Črnomelj 28, Maribor 24, Brnik 28, Lisca 17, ...

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

temperature = {}

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")

    ime_postaje = podatki[0]
    datum = podatki[1]
    temp_maks = int(podatki[2])
    temp_min = int(podatki[3])

    if ime_postaje not in temperature:
        temperature[ime_postaje] = (temp_maks - temp_min, datum)
    else:
        trenutna_razlika = temp_maks - temp_min
        if trenutna_razlika > temperature[ime_postaje][0]:
            temperature[ime_postaje] = (trenutna_razlika, datum)

for postaja, (razlika, datum) in temperature.items():
    print("na postaji", postaja, "je bila največja razlika", razlika, datum)