# Za vse vremenske postaje izpiši povprečja najvišjih dnevnih temperatur. 
# (Opomba: klic round(x, 1) zaokroži podano število x na eno decimalko.) 
# Pazi: različni kraji imajo različno število meritev! Najbrž bosta potrebna dva slovarja. 
# Odgovor: Murska Sobota 15.5, Črnomelj 17.1, Maribor 15.6, Brnik 14.9, Lisca 11.6, ...

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

temperature = {}

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")

    ime_postaje = podatki[0]
    datum = podatki[1]
    temp_maks = int(podatki[2])
    temp_min = int(podatki[3])

    if ime_postaje not in temperature:
        temperature[ime_postaje] = (temp_maks, 1)
    else:
        trenutna_vsota, stevilo_meritev = temperature[ime_postaje]
        temperature[ime_postaje] = (trenutna_vsota + temp_maks, stevilo_meritev + 1)

for postaja, (vsota, stevilo_meritev) in temperature.items():
    povprecje = vsota / stevilo_meritev
    print(postaja, round(povprecje, 1))