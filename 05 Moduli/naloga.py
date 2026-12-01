import csv
import os

MAPA = "vremena"

def kodirnik_postaj():
    kodirnik = {}
    for datoteka in os.listdir(MAPA):
        if not datoteka.endswith(".csv"):
            continue
        with open(os.path.join(MAPA, datoteka), encoding="utf-8") as f:
            vrstice = csv.DictReader(f)
            prva = next(vrstice, None)
        if prva is None:
            continue
        ime = prva["NAME"].split(",")[0].title()
        kodirnik[ime] = prva["STATION"]
    return kodirnik


def popravi(kodirnik):
    popravki = {'Murska Sobota Rakican': 'Murska Sobota',
                'Crnomelj Doblice': 'Črnomelj',
                'Letalisce Edvarda Rusjana Mari': 'Maribor',
                'Letalisce Jozeta Pucnika Ljubl': 'Brnik',
                'Ljubljana Bezigrad': 'Ljubljana',
                'Kocevje': 'Kočevje',
                'Smartno Pri Slovenj Gradcu': 'Smartno pri Slovenj Gradcu',
                'Kredarica': 'Kredarica',
                'Veliki Dolenci': 'Veliki Dolenci',
                'Novo Mesto': 'Novo mesto',
                'Nova Vas Na Blokah': 'Bloke',
                'Celje Medlog': 'Celje',
                'Portoroz Letalisce': 'Portorož',
                'Topol Pri Medvodah': 'Topol pri Medvodah',
                'Ratece Planica': 'Rateče'}
    for staro, novo in popravki.items():
        if staro in kodirnik:
            kodirnik[novo] = kodirnik.pop(staro)


def preberi_meritve(ime_postaje, kodirnik):
    koda = kodirnik[ime_postaje]
    temperature = {}
    with open(os.path.join(MAPA, f"{koda}.csv"), encoding="utf-8") as f:
        for vrstica in csv.DictReader(f):
            tmax = vrstica["TMAX"].strip()
            if not tmax:
                continue
            leto, mesec, dan = vrstica["DATE"].split("-")
            temperature[(int(leto), int(mesec), int(dan))] = int(tmax) / 10
    return temperature


def mrzli_silvester(podatki):
    najboljse_leto = None
    najnizja = None
    for leto in range(1900, 2023):
        kljuc = (leto, 12, 31)
        if kljuc in podatki:
            if najnizja is None or podatki[kljuc] < najnizja:
                najnizja = podatki[kljuc]
                najboljse_leto = leto
    return najboljse_leto