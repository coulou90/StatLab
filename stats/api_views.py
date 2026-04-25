from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import DataSeries
from .serializers import DataSeriesSerializer, StatisticsSerializer
from .utils import parse_data, compute_freq_table

@api_view(['POST'])
def compute_statistics(request):
    serializer = StatisticsSerializer(data=request.data)
    if serializer.is_valid():
        data_str = serializer.validated_data['data']
        var_type = serializer.validated_data['var_type']
        try:
            data_list = parse_data(data_str, var_type)
            freq_table = compute_freq_table(data_list, var_type)
            return Response({
                'freq_table': freq_table,
                'total': len(data_list)
            })
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def list_series(request):
    series = DataSeries.objects.all().order_by('-created_at')
    serializer = DataSeriesSerializer(series, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def save_series(request):
    serializer = DataSeriesSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)