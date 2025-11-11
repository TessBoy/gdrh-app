# 🔗 COMMANDES PRÊTES À COPIER

Voici toutes les commandes que vous allez utiliser pour déployer, prêtes à copier-coller!

---

## 1️⃣ CONFIGURATION GIT INITIALE (Une seule fois)

```powershell
# Configuration globale Git (si première utilisation)
git config --global user.name "Votre Nom Complet"
git config --global user.email "votre_email@gmail.com"
```

**Remplacez:**
- `Votre Nom Complet` par votre vrai nom
- `votre_email@gmail.com` par votre email

---

## 2️⃣ INITIALISER VOTRE REPO LOCAL

```powershell
# Aller dans votre dossier projet
cd d:\PROJET UNNIVERSITAIRE\GDRH

# Initialiser Git
git init

# Ajouter tous les fichiers
git add .

# Créer le premier commit
git commit -m "Initial commit: GRH Application"
```

---

## 3️⃣ UPLOADER SUR GITHUB

```powershell
# Ajouter le lien vers votre repo GitHub
# ⚠️ REMPLACEZ votreusername par votre username GitHub!
git remote add origin https://github.com/votreusername/gdrh-app.git

# Renommer la branche en 'main'
git branch -M main

# Uploader sur GitHub
git push -u origin main
```

**Quand Git demande:**
- Username: Votre username GitHub (ex: tess2025)
- Password: Votre token GitHub (voir ci-dessous)

---

## 🔑 CRÉER UN TOKEN GITHUB (Si demandé)

**Si vous voyez: "Invalid username or password"**

```powershell
# 1. Allez sur: https://github.com/settings/tokens
# 2. Cliquez: "Generate new token (classic)"
# 3. Nom: "PythonAnywhere"
# 4. Cochez: "repo"
# 5. Cliquez: "Generate token"
# 6. COPIEZ le token
# 7. Revenez à PowerShell et collez le token quand demandé
```

---

## 🎪 SUR PYTHONANYWHERE (Bash Console)

```bash
# Cloner votre code
# ⚠️ REMPLACEZ votreusername par votre username GitHub!
git clone https://github.com/votreusername/gdrh-app.git

# Entrer dans le dossier
cd gdrh-app

# Installer les dépendances
pip install -r requirements.txt

# Créer la base de données
python run_setup.py
```

---

## ⚙️ CONFIGURER PYTHONANYWHERE

### Fichier WSGI

Copier le code suivant **EXACTEMENT** (remplacez votreusername):

```python
import sys
path = '/home/votreusername/gdrh-app'
if path not in sys.path:
    sys.path.insert(0, path)
from wsgi import application
```

**Remplacez:**
- `votreusername` par votre username PythonAnywhere

---

## 📝 FUTURES MISES À JOUR

Quand vous modifiez votre code localement:

```powershell
# 1. Depuis PowerShell dans d:\PROJET UNNIVERSITAIRE\GDRH

git add .
git commit -m "Description de vos changements"
git push
```

Puis sur PythonAnywhere:

```bash
# 2. Dans la Bash console PythonAnywhere
cd /home/votreusername/gdrh-app
git pull
```

Enfin sur le Dashboard PythonAnywhere:

```
3. Web → 🟢 Reload votreusername.pythonanywhere.com
```

---

## 🔧 COMMANDES DE DÉPANNAGE

### Vérifier le statut Git
```powershell
git status
```

### Voir l'historique
```powershell
git log --oneline
```

### Annuler le dernier commit (⚠️ Dangereux!)
```powershell
git reset --soft HEAD~1
```

### Sur PythonAnywhere - Vérifier les fichiers
```bash
cd /home/votreusername/gdrh-app
ls -la
```

### Sur PythonAnywhere - Vérifier les données
```bash
python run_setup.py  # Recréer la BD avec données
```

### Sur PythonAnywhere - Compter les employés
```bash
sqlite3 data/hr.db "SELECT COUNT(*) FROM employee;"
```

---

## 🎯 WORKFLOW COMPLET (Rappel)

### Local (PowerShell)
```powershell
cd d:\PROJET UNNIVERSITAIRE\GDRH
git add .
git commit -m "Changements"
git push
```

### PythonAnywhere (Bash)
```bash
cd /home/votreusername/gdrh-app
git pull
```

### PythonAnywhere (Dashboard)
```
Web → 🟢 Reload
```

---

## 📱 VÉRIFICATIONS RAPIDES

### Testez localement d'abord
```powershell
cd d:\PROJET UNNIVERSITAIRE\GDRH
python webapp.py
```

Allez sur: `http://localhost:5000`

### Testez après déploiement
Allez sur: `https://votreusername.pythonanywhere.com`

---

## ✨ COMMANDES VOUS AIDERONT À:

✅ Créer votre repo GitHub  
✅ Uploader votre code  
✅ Configurer PythonAnywhere  
✅ Mettre à jour votre app  
✅ Déboguer les erreurs  

---

## 💡 NOTES

- **Remplacez `votreusername`** partout (3 fois)
- **Remplacez votre nom/email** dans la config
- **Copiez-collez** pour éviter les erreurs de typage
- **Une commande à la fois** (sauf pour git add . et git commit -m)

---

## 🎊 C'EST TOUT!

Vous avez maintenant toutes les commandes pour:
1. Créer votre repo
2. Déployer sur PythonAnywhere
3. Mettre à jour votre app
4. Déboguer les problèmes

**Bonne chance! 🚀**

---

**Besoin d'aide?** Voir TROUBLESHOOTING.md
