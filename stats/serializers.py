from rest_framework import serializers
from .models import DataSeries
from .utils import parse_data, compute_freq_table

class DataSeriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = DataSeries
        fields = ['id', 'name', 'variable_type', 'raw_data', 'created_at']

class StatisticsSerializer(serializers.Serializer):
    data = serializers.CharField()
    var_type = serializers.ChoiceField(choices=['quant_discrete', 'qual_nominal'])