# 🚀 Guide Déploiement PythonAnywhere

## Étape 1: Créer un compte PythonAnywhere

1. Allez sur https://www.pythonanywhere.com
2. Cliquez sur **"Create a free account"**
3. Choisissez un **username** (ex: `gdrh_app`)
   - Votre URL sera: `https://gdrh_app.pythonanywhere.com`
4. Confirmez votre email

---

## Étape 2: Préparer votre code pour PythonAnywhere

### A) Créer un fichier `wsgi.py` à la racine du projet

Ce fichier est **OBLIGATOIRE** pour PythonAnywhere. Créez-le:

```python
# wsgi.py - À la racine d:/PROJET UNNIVERSITAIRE/GDRH/
import sys
import os

# Ajouter le répertoire du projet au chemin Python
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_dir)

# Initialiser la base de données si nécessaire
from app.db import init_db
init_db()

# Importer l'application Flask
from webapp import app
application = app  # Important: PythonAnywhere cherche 'application'
```

### B) Créer un fichier `.gitignore`

```
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.venv
*.egg-info/
dist/
build/
data/hr.db
data/exports/
.DS_Store
*.log
```

### C) Mettre à jour `requirements.txt`

Vérifiez que vous avez:
```
Flask==2.3.3
SQLAlchemy==1.4.46
Flask-SQLAlchemy==3.0.5
python-dateutil==2.8.2
tabulate==0.9.0
gunicorn==21.2.0
```

---

## Étape 3: Uploader votre code sur GitHub

C'est le plus simple pour PythonAnywhere!

### A) Créer un repo GitHub

1. Allez sur https://github.com/new
2. Nom du repo: `gdrh-app`
3. Description: "Gestionnaire RH - HR Management System"
4. Sélectionnez **"Public"** (ou Private si vous préférez)
5. ✅ Create repository

### B) Uploader votre code

Dans PowerShell, à la racine du projet:

```powershell
# Initialiser git
git init

# Ajouter les fichiers
git add .

# Commit initial
git commit -m "Initial commit: GRH App"

# Ajouter le remote (remplacez USERNAME par votre pseudo GitHub)
git remote add origin https://github.com/USERNAME/gdrh-app.git

# Uploader
git branch -M main
git push -u origin main
```

**Besoin d'authentification?** Créez un token GitHub:
- Allez sur https://github.com/settings/tokens
- Générez un nouveau token avec permissions `repo`
- Utilisez-le comme mot de passe quand git demande

---

## Étape 4: Configurer PythonAnywhere

### A) Connectez-vous à votre compte PythonAnywhere

Dashboard → **Web** (menu du haut)

### B) Créer une nouvelle Web App

1. Cliquez **"Add a new web app"**
2. Sélectionnez **Python 3.10** (ou plus récent)
3. Cliquez **"Flask"**
4. Choisissez le chemin: `/home/votre_username/gdrh-app` ou laisser par défaut

### C) Cloner votre repo GitHub

Onglet **"Consoles"** → Ouvrez une **Bash console**:

```bash
cd /home/votre_username
git clone https://github.com/USERNAME/gdrh-app.git
cd gdrh-app
```

### D) Installer les dépendances

Toujours dans la console Bash:

```bash
# Entrer dans l'environnement virtuel (PythonAnywhere le crée automatiquement)
workon votre_username  # ou source /home/votre_username/.virtualenvs/votre_username/bin/activate

# Installer les requirements
pip install -r requirements.txt
```

### E) Configurer le fichier WSGI

1. Allez dans **"Web"** (menu du haut)
2. Sous **"Code"** → Cliquez sur le fichier **WSGI configuration file**
3. Cherchez la section Flask et remplacez par:

```python
# /var/www/votre_username_pythonanywhere_com_wsgi.py

import sys
path = '/home/votre_username/gdrh-app'
if path not in sys.path:
    sys.path.append(path)

# Initialiser la BD
from app.db import init_db
init_db()

from webapp import app as application
```

4. Cliquez **"Save"** (bouton vert en haut à droite)

### F) Configuration statique (Images, CSS)

1. Dans l'onglet **"Web"**
2. Sous **"Static files"**, si vide, rien à faire (Flask les servira)
3. Sinon, mappez:
   - URL: `/static/`
   - Directory: `/home/votre_username/gdrh-app/static/`

---

## Étape 5: Lancer l'application

### A) Reload l'app

Sur la page **"Web"** de PythonAnywhere, cliquez le gros bouton vert:
```
🟢 Reload votre_username.pythonanywhere.com
```

### B) Vérifiez les erreurs

Si erreur, allez dans **"Log files"**:
- **Error log**: `/var/log/votre_username_pythonanywhere_com_server.log`
- **Server log**: `/var/log/votre_username_pythonanywhere_com_access.log`

Cliquez sur les fichiers log pour voir les erreurs en direct.

---

## Étape 6: Accéder à votre app

Votre application est maintenant disponible sur:
```
https://votre_username.pythonanywhere.com
```

**Testez depuis:**
- 🖥️ Votre PC: https://votre_username.pythonanywhere.com
- 📱 Votre téléphone: même URL (responsive mobile!)
- 🌍 N'importe quel appareil avec navigateur

---

## 🔧 Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'app'"

**Solution:**
Dans le WSGI file, assurez-vous:
```python
import sys
path = '/home/votre_username/gdrh-app'
if path not in sys.path:
    sys.path.insert(0, path)
```

### ❌ "No module named 'flask'"

**Solution:**
```bash
workon votre_username
pip install -r requirements.txt
```

### ❌ "502 Bad Gateway"

1. Allez dans **"Web"**
2. Cliquez **"Reload votre_username.pythonanywhere.com"**
3. Vérifiez les Error logs

### ❌ La base de données est vide

**Solution:**
Dans la Bash console:
```bash
cd /home/votre_username/gdrh-app
python run_setup.py
```

Cela créera la BD et y ajoutera les données d'exemple.

---

## 📝 Fichiers à Vérifier

Avant de déployer, assurez-vous que:

✅ `wsgi.py` existe à la racine  
✅ `webapp.py` est correct (`app` doit être l'objet Flask)  
✅ `requirements.txt` a tous les packages  
✅ `app/models.py`, `app/db.py`, `app/crud.py` existent  
✅ `templates/` a tous les fichiers HTML  
✅ `.gitignore` existe (pour ne pas uploader `data/hr.db`)

---

## 🎉 Prochaines Étapes

Une fois déployé:

1. **Testez tout:** Ajoutez un employé, supprimez un poste, exportez les données
2. **Partagez l'URL:** `https://votre_username.pythonanywhere.com`
3. **Améliorez:** Ajoutez plus de fonctionnalités!

---

## 💡 Limites du Plan Gratuit PythonAnywhere

- Application dormira après 3 mois d'inactivité
- Seulement HTTP (pas HTTPS)
- 100 MB stockage disque
- Pas d'accès à fichiers externes

Pour lever ces limites, passez au plan payant (~5€/mois).

---

**Besoin d'aide?** Allez sur https://www.pythonanywhere.com/help/
