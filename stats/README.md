# StatLab - Application de Statistiques Descriptives

StatLab est une application web interactive développée avec **Django** qui permet de collecter, traiter et représenter des données statistiques. Elle offre une interface utilisateur moderne (thème clair/sombre, style cyberpunk), des calculs automatiques (effectifs, fréquences, fréquences cumulées) et des graphiques dynamiques (diagrammes en barres, camemberts avec zoom). L'application inclut également la sauvegarde/chargement de séries, l'import/export CSV, une API REST, des tests automatisés, et une configuration Dockerisée.

## Fonctionnalités principales

- **Saisie des données** : variables quantitatives discrètes ou qualitatives nominales.
- **Calculs statistiques** : tableaux d'effectifs, fréquences, fréquences cumulées croissantes et décroissantes.
- **Visualisations** : diagramme en barres (effectifs) et camembert (fréquences) avec zoom et pan interactifs (Chart.js).
- **Gestion des séries** : sauvegarde, chargement, recherche et pagination.
- **Export** : PDF, PNG, CSV.
- **Import CSV** : fichiers colonne unique (séparateur `;`).
- **API REST** (Django REST Framework) : endpoints pour calculs et gestion des séries.
- **Design adaptatif** : thème clair/sombre, interface responsive.
- **Dockerisation** : Dockerfile et docker-compose.yml.
- **Variables d'environnement** : `.env` pour `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`.
- **Tests** : unitaires et d'intégration.

## Technologies utilisées

- **Backend** : Django 6.0, Django REST Framework
- **Base de données** : SQLite (par défaut), PostgreSQL possible via Docker
- **Frontend** : Bootstrap 5, Chart.js + plugin zoom
- **Export** : html2canvas, jsPDF
- **Notifications** : Toastr
- **Environnement** : Python 3.13, pip, venv, dotenv
- **Conteneurisation** : Docker, Docker Compose

## Installation et exécution

### Prérequis

- Python 3.13 ou supérieur
- Git (optionnel)
- Docker (optionnel)

### 1. Cloner ou télécharger le projet

```bash
git clone https://github.com/coulou90/StatLab.git
cd statlab

### 2. Créer et activer un environnement virtuel

python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
# ou .\venv\Scripts\activate   (cmd)
# ou source venv/bin/activate   (Linux/Mac)

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```
Si vous n'avez pas de requirements.txt, installez manuellement :

```bash
pip install django djangorestframework python-dotenv numpy
```

### 4. Configurer les variables d'environnement
Créez un fichier .env à la racine :

```ini
SECRET_KEY=votre_cle_secrete_unique
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5. Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Lancer le serveur de développement

```bash
python manage.py runserver
```

Accédez à http://127.0.0.1:8000/.

### Utilisation avec Docker

#### Construction et lancement

```bash
docker-compose up --build
```

L'application sera disponible sur http://localhost:8000.

### Arrêt

```bash
docker-compose down
```
### API REST
#### Endpoints
Méthode	URL	Description
POST	/api/compute/	Calcule les statistiques à partir de données brutes
GET	/api/series/	Liste toutes les séries sauvegardées
POST	/api/series/save/	Sauvegarde une nouvelle série

### Exemple de requête /api/compute/
```json
{
  "data": "12, 15, 12, 18",
  "var_type": "quant_discrete"
}
```
### Réponse
```json
{
  "freq_table": [
    {"modality": 12, "count": 2, "frequency": 0.5, "cumulative_freq": 0.5, "cumulative_freq_desc": 1.0},
    {"modality": 15, "count": 1, "frequency": 0.25, "cumulative_freq": 0.75, "cumulative_freq_desc": 0.5},
    {"modality": 18, "count": 1, "frequency": 0.25, "cumulative_freq": 1.0, "cumulative_freq_desc": 0.25}
  ],
  "total": 4
}
```

### Tests automatisés
```bash
python manage.py test stats.tests
```
Structure du projet
text
statlab/
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env (ignoré par Git)
├── statlab/                     # Configuration du projet
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py / wsgi.py
│   └── __init__.py
└── stats/                       # Application principale
    ├── models.py                # DataSeries
    ├── forms.py                 # DataInputForm, SaveSeriesForm
    ├── views.py                 # index, export_csv, import_csv, etc.
    ├── api_views.py             # endpoints REST
    ├── serializers.py           # pour l’API
    ├── utils.py                 # parse_data, compute_freq_table, validate_data
    ├── templates/
    │   ├── base.html            # squelette (thème, notifications)
    │   ├── index.html           # page principale
    │   └── series_list.html     # liste des séries (optionnel)
    ├── static/
    │   ├── css/style.css        # styles cyberpunk
    │   └── js/export.js         # export PDF/PNG
    ├── tests/                   # tests unitaires
    │   ├── test_utils.py
    │   └── test_views.py
    └── migrations/
Améliorations possibles
Support des variables quantitatives continues (histogrammes).

Diagramme en barres empilées.

Export Excel.

Authentification utilisateur.

Graphiques 3D ou plus avancés (Plotly).

Auteurs
Votre nom – Souleymane Coulibaly

Licence
MIT

text

Ce README est complet et prêt à être utilisé. Pensez à ajouter vos propres captures d’écran si nécessaire.