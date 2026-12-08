import os

def preberi_vrstico(direktorij, vrstica):
    """Vrne (znak, direktorij, vrstica) iz podane vrstice edine .txt datoteke."""
    pot = os.path.join("datoteke", direktorij)
    ime = next(f for f in os.listdir(pot) if f.endswith(".txt"))
    with open(os.path.join(pot, ime), encoding="utf-8") as f:
        for i, vr in enumerate(f):
            if i == vrstica:
                vr = vr.rstrip("\r\n")  # ne strip(): presledki so del sporočila
                break
    znak = vr[0]
    naslednji, st = vr[2:].rsplit(",", 1)
    return znak, naslednji, int(st)

def beri(direktorij, vrstica):
    sporocilo = ""
    while True:
        znak, direktorij, vrstica = preberi_vrstico(direktorij, vrstica)
        sporocilo += znak
        if znak == ".":
            return sporocilo

zacetki = [('rokav-ocean', 31), ('reka-med/marelica-zvezda', 34),
           ('zelje-testenine/luna-avtobus/blitva-drevo', 42), ('zelje-testenine/banane-teta', 99),
           ('boj-princesa/telefon-ples/hamburger-balon', 76)]

import unittest
import warnings

class Test(unittest.TestCase):
    def test(self):
        warnings.simplefilter("ignore", ResourceWarning)
        dolzine = (31, 29, 24, 26, 31)
        for (direktorij, vrstica), dolzina in zip(zacetki, dolzine):
            sporocilo = beri(direktorij, vrstica)
            print(sporocilo)
            self.assertEqual(dolzina, len(sporocilo))


if __name__ == "__main__":
    unittest.main()