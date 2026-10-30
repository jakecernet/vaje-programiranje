# Izpiši najvišje temperature, izmerjene na vsaki posamični postaji. 
# Odgovor: Murska Sobota 40, Črnomelj 40, Maribor 40, Brnik 38, Lisca 35, ...

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

temperature = {}    

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")

    ime_postaje = podatki[0]
    datum = podatki[1]
    temp_maks = int(podatki[2])
    temp_min = int(podatki[3])

    if ime_postaje not in temperature:
        temperature[ime_postaje] = temp_maks
    else:
        if temp_maks > temperature[ime_postaje]:
            temperature[ime_postaje] = temp_maks

for postaja, temp in temperature.items():
    print(postaja, temp)