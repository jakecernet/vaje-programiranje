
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