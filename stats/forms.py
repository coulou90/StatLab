from django import forms
from .models import DataSeries

class DataInputForm(forms.Form):
    series_name = forms.CharField(max_length=200, label="Nom de la série", required=False)
    variable_type = forms.ChoiceField(choices=[('quant_discrete', 'Quantitative discrète'),
                                               ('qual_nominal', 'Qualitative nominale')],
                                      label="Type de variable")
    data = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Ex: 12, 15, 12, 18, 20, 15'}),
                           label="Données (séparées par des virgules)")

class SaveSeriesForm(forms.ModelForm):
    class Meta:
        model = DataSeries
        fields = ['name', 'variable_type', 'raw_data']