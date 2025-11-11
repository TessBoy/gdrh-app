# Gestionnaire RH (prototype)

Petit prototype Python pour gérer les employés, postes, congés et départs.

Pré-requis
- Python 3.8+

Installation
1. Créer un environnement virtuel puis installer les dépendances:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Usage rapide
- Initialiser la base et peupler des données d'exemple:

```powershell
python run_setup.py
```

- Lister des rapports (exemples):

```powershell
python scripts\report.py
```

Tests

```powershell
pytest -q
```

Fichiers importants
- `app/` : code applicatif (DB, modèles, CRUD)
- `scripts/` : seed et rapports
- `run_setup.py` : crée la BD et ajoute des données d'exemple
