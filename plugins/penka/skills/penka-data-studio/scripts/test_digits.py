import unittest
from normalize_digits import clean
class Digits(unittest.TestCase):
    def test_persian(self):self.assertEqual(clean('۱۲۳'),'123')
    def test_arabic(self):self.assertEqual(clean('٠٤٥'),'045')
    def test_leading(self):self.assertEqual(clean('0012'),'0012')
    def test_spaces(self):self.assertEqual(clean('  a  b  '),'a  b')
    def test_blank(self):self.assertEqual(clean('   '),'')
    def test_mixed(self):self.assertEqual(clean('  AB-۰1/٣  '),'AB-01/3')
    def test_plain(self):self.assertEqual(clean('abc'),'abc')
    def test_zero(self):self.assertEqual(clean('0'),'0')
if __name__=='__main__':unittest.main()
