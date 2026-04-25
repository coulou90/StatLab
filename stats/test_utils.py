from django.test import TestCase
from stats.utils import parse_data, compute_freq_table

class UtilsTestCase(TestCase):
    def test_parse_data_quantitative(self):
        data = "12,15,12,18"
        result = parse_data(data, 'quant_discrete')
        self.assertEqual(result, [12.0, 15.0, 12.0, 18.0])

    def test_compute_freq_table(self):
        data = [12,15,12]
        table = compute_freq_table(data, 'quant_discrete')
        self.assertEqual(len(table), 2)
        self.assertEqual(table[0]['count'], 2)