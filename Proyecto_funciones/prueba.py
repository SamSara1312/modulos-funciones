import unittest
from matematicas import area_circulo, perimetro_circulo, es_primo, factorial
from validaciones import puede_votar, es_palindromo, es_email_valido

class TestProyecto(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(area_circulo(5), 78.54, places=2)
    def test_perimetro(self):
        self.assertAlmostEqual(perimetro_circulo(5), 31.42, places=2)
    def test_primo(self):
        self.assertTrue(es_primo(7))
        self.assertFalse(es_primo(8))
    def test_factorial(self):
        self.assertEqual(factorial(5), 120)
    def test_votar(self):
        self.assertTrue(puede_votar(20))
        self.assertFalse(puede_votar(16))
    def test_palindromo(self):
        self.assertTrue(es_palindromo("Ana"))
        self.assertFalse(es_palindromo("Hola"))
    def test_email(self):
        self.assertTrue(es_email_valido("test@gmail.com"))
        self.assertFalse(es_email_valido("test.com"))

if __name__ == "__main__":
    unittest.main()