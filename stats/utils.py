from collections import Counter

def parse_data(data_str, var_type):
    """Convertit la chaîne en liste selon le type."""
    items = [item.strip() for item in data_str.split(',') if item.strip()]
    if var_type == 'quant_discrete':
        try:
            return [float(x.replace(',', '.')) for x in items]
        except ValueError:
            raise ValueError("Les données quantitatives doivent être des nombres (utilisez le point ou la virgule).")
    else:
        return items

def compute_freq_table(data, var_type):
    """Retourne une liste de dictionnaires : modalité, effectif, fréquence, fréquences cumulées."""
    n = len(data)
    counter = Counter(data)
    if var_type == 'quant_discrete':
        modalities = sorted(counter.keys())
    else:
        modalities = sorted(counter.keys(), key=str)
    table = []
    cumul = 0
    for mod in modalities:
        eff = counter[mod]
        freq = eff / n
        cumul += eff
        cum_freq = cumul / n
        table.append({
            'modality': mod,
            'count': eff,
            'frequency': freq,
            'cumulative_freq': cum_freq,
        })
    # fréquences cumulées décroissantes
    dec_cumul = 0
    for i in range(len(table)-1, -1, -1):
        dec_cumul += table[i]['count']
        table[i]['cumulative_freq_desc'] = dec_cumul / n
    return table

def validate_data(data_list, var_type):
    """Vérifie les données : valeurs manquantes, aberrantes (pour quantitatives)."""
    if not data_list:
        raise ValueError("Aucune donnée fournie.")
    if any(x is None or (isinstance(x, str) and x.strip() == "") for x in data_list):
        raise ValueError("Des données sont manquantes (valeurs vides).")
    if var_type == 'quant_discrete':
        try:
            # Vérification basique des outliers (sans numpy pour éviter dépendance)
            numeric = [float(x) for x in data_list]
            # Calcul simple des quartiles
            sorted_numeric = sorted(numeric)
            q1_index = len(sorted_numeric) // 4
            q3_index = q1_index * 3
            q1 = sorted_numeric[q1_index]
            q3 = sorted_numeric[q3_index]
            iqr = q3 - q1
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr
            outliers = [x for x in numeric if x < lower_bound or x > upper_bound]
            if outliers:
                # On ne bloque pas, juste on pourrait logger
                pass
        except:
            pass
    return True