# Kateri sta najvišja in najnižja temperatura, izmerjeni kadarkoli v Sloveniji 
# (na eni od teh vremenskih postaj, ne drugo)? 
# Odgovor: najvišja: 40, najnižja: -32

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

temperature = []

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")

    ime_postaje = podatki[0]
    datum = podatki[1]
    temp_maks = int(podatki[2])
    temp_min = int(podatki[3])

    temperature.append(temp_maks)
    temperature.append(temp_min)

najvisja_temp = max(temperature)
najnizja_temp = min(temperature)

print("Najvišja temperatura:", najvisja_temp)
print("Najnižja temperatura:", najnizja_temp)
