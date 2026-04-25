from django.test import TestCase, Client
from django.urls import reverse
from stats.models import DataSeries

class ViewsTestCase(TestCase):
    def test_index_get(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)

    def test_save_series(self):
        response = self.client.post(reverse('index'), {
            'save': 'save',
            'name': 'Test',
            'variable_type': 'quant_discrete',
            'raw_data': '1,2,3'
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(DataSeries.objects.filter(name='Test').exists())