# Ponovi točke 1-4 samo za leto 2023. :) (Spomni se, da imajo nizi metodo startswith.)

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

meritve = {}
minimalne_temperature = {}

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")

    ime_postaje = podatki[0]
    datum = podatki[1]
    temp_maks = int(podatki[2])
    temp_min = int(podatki[3])

    if datum.startswith("2023"):
        if ime_postaje not in meritve:
            meritve[ime_postaje] = []
            minimalne_temperature[ime_postaje] = []
        meritve[ime_postaje].append(temp_maks)
        minimalne_temperature[ime_postaje].append(temp_min)

# 1. Povprečna najvišja temperatura za vsako postajo.
povprecne_temperature = {
    postaja: round(sum(temperature) / len(temperature), 1)
    for postaja, temperature in meritve.items()
}
print("Povprečne najvišje temperature:", povprecne_temperature)

# 2. Najvišja in najnižja izmerjena najvišja temperatura za vsako postajo.
najvisje_temperature = {
    postaja: max(temperature)
    for postaja, temperature in meritve.items()
}
najnizje_temperature = {
    postaja: min(temperature)
    for postaja, temperature in meritve.items()
}
print("Najvišje izmerjene najvišje temperature:", najvisje_temperature)
print("Najnižje izmerjene najvišje temperature:", najnizje_temperature)

# 3. Najvišja in najnižja povprečna temperatura med postajami.
postaja_z_najvisjim_povprecjem = max(
    povprecne_temperature, key=povprecne_temperature.get
)
postaja_z_najnizjim_povprecjem = min(
    povprecne_temperature, key=povprecne_temperature.get
)
print(
    "Najvišje povprečje:",
    postaja_z_najvisjim_povprecjem,
    povprecne_temperature[postaja_z_najvisjim_povprecjem],
)
print(
    "Najnižje povprečje:",
    postaja_z_najnizjim_povprecjem,
    povprecne_temperature[postaja_z_najnizjim_povprecjem],
)

# 4. Najnižja izmerjena minimalna temperatura za vsako postajo.
najhladnejse_temperature = {
    postaja: min(temperature)
    for postaja, temperature in minimalne_temperature.items()
}
print("Najnižje izmerjene minimalne temperature:", najhladnejse_temperature)


