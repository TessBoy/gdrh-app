# 🔧 Dépannage PythonAnywhere

## ❌ Erreurs Courants & Solutions

---

## 1️⃣ "502 Bad Gateway"

### 🔍 Cause
L'application Flask ne démarre pas.

### ✅ Solutions

**A) Reload l'app**
1. Allez: **Web** (menu du haut)
2. Cliquez: **🟢 Reload votreusername.pythonanywhere.com**
3. Attendez 5 secondes

**B) Vérifier les Error logs**
1. Allez: **Web**
2. Scroll vers le bas
3. Cliquez: **"Error log"** sous "Log files"
4. Cherchez la ligne rouge `ERROR`
5. Lisez le message d'erreur

**C) Vérifier le fichier WSGI**
1. Allez: **Web** → le fichier WSGI
2. Vérifiez qu'il y a:
```python
from wsgi import application
```
3. Pas d'erreur de syntaxe

**D) Redémarrer la console**
1. Allez: **Consoles**
2. Fermez et rouvrez une **Bash console**
3. Retournez dans: **Web** → Reload

---

## 2️⃣ "ModuleNotFoundError: No module named 'app'"

### 🔍 Cause
Le fichier WSGI n'a pas le bon chemin Python.

### ✅ Solution

Allez dans **Web** → le fichier WSGI et remplacez **TOUT** par:

```python
import sys
path = '/home/votreusername/gdrh-app'
if path not in sys.path:
    sys.path.insert(0, path)

from wsgi import application
```

**Remplacez `votreusername`** par votre username!

Cliquez **Save** et reload l'app.

---

## 3️⃣ "ModuleNotFoundError: No module named 'flask'"

### 🔍 Cause
Les dépendances n'ont pas été installées.

### ✅ Solution

1. Allez: **Consoles** → **Bash**
2. Tapez:
```bash
cd /home/votreusername/gdrh-app
pip install -r requirements.txt
```
3. Attendez que ça finisse (vert = succès)
4. Retournez: **Web** → Reload

---

## 4️⃣ "No such file or directory: 'wsgi.py'"

### 🔍 Cause
Le fichier WSGI.py n'a pas le bon chemin.

### ✅ Solution

A) Vérifier que `wsgi.py` existe:
```bash
cd /home/votreusername/gdrh-app
ls -la wsgi.py
```

Vous devriez voir:
```
-rw-r--r-- 1 votreusername votreusername 500 Nov 11 10:00 wsgi.py
```

B) Si c'est pas là, créer le fichier:
```bash
cat > wsgi.py << 'EOF'
import sys
import os
from app.db import init_db
from webapp import app

project_dir = os.path.dirname(os.path.abspath(__file__))
if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

init_db()
application = app
EOF
```

C) Reload l'app

---

## 5️⃣ "ImportError: cannot import name 'SessionLocal'"

### 🔍 Cause
Le fichier `app/db.py` n'existe pas ou est mal écrit.

### ✅ Solution

Vérifier que `app/db.py` existe et contient:

```bash
cat /home/votreusername/gdrh-app/app/db.py
```

Vous devriez voir:
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
...
SessionLocal = sessionmaker(...)
```

Si c'est vide, réuploadez depuis GitHub:
```bash
cd /home/votreusername
rm -rf gdrh-app
git clone https://github.com/votreusername/gdrh-app.git
cd gdrh-app
pip install -r requirements.txt
python run_setup.py
```

---

## 6️⃣ L'app est vide (pas de données)

### 🔍 Cause
La base de données n'a pas été créée.

### ✅ Solution

1. Allez: **Consoles** → **Bash**
2. Tapez:
```bash
cd /home/votreusername/gdrh-app
python run_setup.py
```

3. Vous devriez voir:
```
Database initialized!
Sample data inserted!
```

4. Rechargez l'app: **Web** → Reload

---

## 7️⃣ "PermissionError: Permission denied"

### 🔍 Cause
Pas d'accès au fichier/dossier.

### ✅ Solution

```bash
cd /home/votreusername/gdrh-app
chmod 755 -R .
chmod 644 *.py
```

Puis reload l'app.

---

## 8️⃣ L'app est très lente

### 🔍 Cause
Plan gratuit PythonAnywhere a des limites.

### ✅ Solutions

**A) Accepter la lenteur**
- Normal sur plan gratuit
- Peut prendre 10-30 secondes

**B) Optimiser le code**
- Réduire les requêtes BD
- Ajouter du caching

**C) Passer au plan payant**
- ~5€/mois pour bien plus rapide
- Clique: **Account** → upgrade

---

## 9️⃣ Les fichiers n'ont pas changé après `git push`

### 🔍 Cause
Vous n'avez pas pull les changements.

### ✅ Solution

```bash
cd /home/votreusername/gdrh-app
git pull origin main
pip install -r requirements.txt
```

Reload l'app.

---

## 🔟 "fatal: not a git repository"

### 🔍 Cause
Le dossier n'a pas été cloné avec git.

### ✅ Solution

Supprimer et recloner:
```bash
cd /home/votreusername
rm -rf gdrh-app
git clone https://github.com/votreusername/gdrh-app.git
cd gdrh-app
pip install -r requirements.txt
python run_setup.py
```

---

## 🔗 Pour Voir les Logs Détaillés

### Server log
1. **Web** (menu du haut)
2. Scroll bas → **Log files**
3. Cliquez: **Server log** (accès en direct)

### Error log
1. **Web**
2. **Log files**
3. Cliquez: **Error log**

### View logs (du navigateur)
1. **Web**
2. **Log files**
3. Cliquez sur un fichier
4. Voir le contenu complet

---

## 💡 Astuces Rapides

### Vérifier que le code est à jour
```bash
cd /home/votreusername/gdrh-app
git status  # voir si des changements
git log --oneline  # voir l'historique
```

### Vérifier la BD
```bash
cd /home/votreusername/gdrh-app
ls -lh data/hr.db  # voir taille
sqlite3 data/hr.db "SELECT COUNT(*) FROM employee;"  # compter employés
```

### Tester localement (en Bash)
```bash
cd /home/votreusername/gdrh-app
python -m flask run --host=0.0.0.0 --port=5000 &
# puis allez sur: https://votreusername.pythonanywhere.com:5000
```

### Nettoyer les caches
```bash
cd /home/votreusername/gdrh-app
find . -type d -name __pycache__ -exec rm -rf {} +
find . -name "*.pyc" -delete
```

---

## 📞 Besoin d'aide?

1. **Vérifier les Error logs** (c'est le plus utile!)
2. **Lire le message d'erreur** attentivement
3. **Google le message** (souvent une solution existe)
4. **PythonAnywhere Help**: https://www.pythonanywhere.com/help/

---

**Bon luck! 🚀**
