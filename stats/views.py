from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from .forms import DataInputForm, SaveSeriesForm
from .models import DataSeries
from .utils import parse_data, compute_freq_table
import json
import csv

def index(request):
    form = DataInputForm()
    results = None
    current_data = None
    var_type = None
    saved_series = DataSeries.objects.all().order_by('-created_at')

    # Chargement d'une série existante
    series_id = request.GET.get('load')
    if series_id:
        series = get_object_or_404(DataSeries, pk=series_id)
        form = DataInputForm(initial={
            'series_name': series.name,
            'variable_type': series.variable_type,
            'data': series.raw_data,
        })
        try:
            data_list = parse_data(series.raw_data, series.variable_type)
            freq_table = compute_freq_table(data_list, series.variable_type)
            results = {
                'table': freq_table,
                'total': len(data_list),
                'var_type': series.variable_type,
            }
            current_data = series.raw_data
            var_type = series.variable_type
            messages.success(request, f"Série '{series.name}' chargée avec succès.")
        except ValueError as e:
            results = {'error': str(e)}
            messages.error(request, f"Erreur lors du chargement : {str(e)}")

    if request.method == 'POST':
        if 'save' in request.POST:
            save_form = SaveSeriesForm(request.POST)
            if save_form.is_valid():
                save_form.save()
                messages.success(request, "Série sauvegardée avec succès !")
                # Récupération des données pour réafficher les résultats
                current_data = request.POST.get('raw_data')
                var_type = request.POST.get('variable_type')
                try:
                    data_list = parse_data(current_data, var_type)
                    freq_table = compute_freq_table(data_list, var_type)
                    results = {
                        'table': freq_table,
                        'total': len(data_list),
                        'var_type': var_type,
                    }
                except ValueError as e:
                    results = {'error': str(e)}
                # Reconstruire le formulaire
                form = DataInputForm(initial={
                    'series_name': request.POST.get('name', ''),
                    'variable_type': var_type,
                    'data': current_data,
                })
                saved_series = DataSeries.objects.all().order_by('-created_at')
                return render(request, 'index.html', {
                    'form': form,
                    'results': results,
                    'saved_series': saved_series,
                    'current_data': current_data,
                    'var_type': var_type,
                })
            else:
                messages.error(request, "Erreur lors de la sauvegarde. Vérifiez le nom.")
        else:
            form = DataInputForm(request.POST)
            if form.is_valid():
                current_data = form.cleaned_data['data']
                var_type = form.cleaned_data['variable_type']
                try:
                    data_list = parse_data(current_data, var_type)
                    freq_table = compute_freq_table(data_list, var_type)
                    results = {
                        'table': freq_table,
                        'total': len(data_list),
                        'var_type': var_type,
                    }
                    messages.success(request, "Calculs effectués avec succès.")
                except ValueError as e:
                    results = {'error': str(e)}
                    messages.error(request, f"Erreur dans les données : {str(e)}")
            else:
                messages.error(request, "Formulaire invalide. Vérifiez les champs.")

    return render(request, 'index.html', {
        'form': form,
        'results': results,
        'saved_series': saved_series,
        'current_data': current_data,
        'var_type': var_type,
    })

def series_list(request):
    series = DataSeries.objects.all().order_by('-created_at')
    return render(request, 'series_list.html', {'series': series})

def export_data(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        return JsonResponse({'status': 'ok', 'data': data})
    return JsonResponse({'error': 'Invalid request'}, status=400)

def export_csv(request):
    """Exporte les résultats statistiques en CSV"""
    data_str = request.GET.get('data', '')
    var_type = request.GET.get('type', 'quant_discrete')
    if not data_str:
        return HttpResponse("Aucune donnée", status=400)
    data_list = parse_data(data_str, var_type)
    freq_table = compute_freq_table(data_list, var_type)
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="statistiques.csv"'
    writer = csv.writer(response, delimiter=';')
    writer.writerow(['Modalité', 'Effectif', 'Fréquence', 'Fréq. cumulée croissante', 'Fréq. cumulée décroissante'])
    total = len(data_list)
    for row in freq_table:
        writer.writerow([row['modality'], row['count'], f"{row['frequency']:.3f}", f"{row['cumulative_freq']:.3f}", f"{row['cumulative_freq_desc']:.3f}"])
    writer.writerow(['Total', total, '', '', ''])
    return response

@csrf_exempt
def import_csv(request):
    """Importe un fichier CSV (une colonne de données)"""
    if request.method == 'POST' and request.FILES.get('csv_file'):
        file = request.FILES['csv_file']
        content = file.read().decode('utf-8').splitlines()
        reader = csv.reader(content, delimiter=';')
        data_values = []
        for row in reader:
            if row:
                val = row[0].strip()
                if val:
                    data_values.append(val)
        data_str = ', '.join(data_values)
        # Détermination automatique du type
        try:
            [float(x.replace(',', '.')) for x in data_values]
            var_type = 'quant_discrete'
        except ValueError:
            var_type = 'qual_nominal'
        return JsonResponse({'status': 'ok', 'data': data_str, 'var_type': var_type})
    return JsonResponse({'error': 'Invalid request'}, status=400)