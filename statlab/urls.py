from django.contrib import admin
from django.urls import path
from stats import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('series/', views.series_list, name='series_list'),
    path('export/', views.export_data, name='export_data'),
    path('export/csv/', views.export_csv, name='export_csv'),
    path('import/csv/', views.import_csv, name='import_csv'),
]
from stats.api_views import compute_statistics, list_series, save_series

urlpatterns += [
    path('api/compute/', compute_statistics, name='api_compute'),
    path('api/series/', list_series, name='api_series_list'),
    path('api/series/save/', save_series, name='api_series_save'),
]