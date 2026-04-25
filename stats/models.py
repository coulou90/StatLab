from django.db import models

class DataSeries(models.Model):
    TYPE_CHOICES = [
        ('quant_discrete', 'Quantitative discrète'),
        ('qual_nominal', 'Qualitative nominale'),
    ]
    name = models.CharField(max_length=200, verbose_name="Nom de la série", blank=True, default="Série sans nom")
    variable_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    raw_data = models.TextField(help_text="Données séparées par des virgules")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_variable_type_display()})"