# Kaj pa povprečne (najvišje) temperature po mesecih? 
# Odgovor: Januar 2.4, Februar 5.5, Marec 10.8, April 15.7, Maj 20.7, ...

datoteka = open("vremenske-postaje.txt", encoding="utf-8")

temperature = {}
meseci = {
    "01": "Januar",
    "02": "Februar",
    "03": "Marec",
    "04": "April",
    "05": "Maj",
    "06": "Junij",
    "07": "Julij",
    "08": "Avgust",
    "09": "September",
    "10": "Oktober",
    "11": "November",
    "12": "December"
}

for vrstica in datoteka:
    podatki = vrstica.strip().split(",")
    ime_postaje = podatki[0]
    datum_meritve = podatki[1]
    temperatura = int(podatki[2])

    if ime_postaje == "Ljubljana":
        mesec = datum_meritve.split("-")[1]

        if mesec not in temperature:
            temperature[mesec] = [temperatura]
        else:
            temperature[mesec].append(temperatura)

for mesec, temp_list in temperature.items():
    povprecna_temp = round(sum(temp_list) / len(temp_list), 1)
    print(f"{meseci[mesec]}: {povprecna_temp}")