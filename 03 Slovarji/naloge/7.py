# Kakšne so najvišje izmerjene temperature v Ljubljani za posamične mesece v letu? 
# Se pravi, kakšna je bila najvišja temperatura januarja, februarja itn? 
# (Izbereš lahko tudi drug kraj, recimo Kredarico.) 
# (Nasvet: datum razbij na leto, mesec in dan. Potem predalčkaš po mesecih.) 
# Odgovor: Januar 16, Februar 22, Marec 25, April 29, Maj 33, ...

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
            temperature[mesec] = temperatura
        else:
            if temperatura > temperature[mesec]:
                temperature[mesec] = temperatura

for mesec, temp in temperature.items():
    print(f"{meseci[mesec]}: {temp}")
