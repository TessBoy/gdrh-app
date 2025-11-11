# ⚡ QUICK START: Déployer en 30 Minutes

## 🎯 Plan Rapide

| Temps | Action | Où? |
|-------|--------|-----|
| 0-5 min | Créer comptes GitHub + PythonAnywhere | GitHub.com + PythonAnywhere.com |
| 5-10 min | Git push votre code | PowerShell |
| 10-20 min | Configurer PythonAnywhere | PythonAnywhere Dashboard |
| 20-30 min | Tester l'app en ligne | Navigateur |

---

## 🚀 Les 10 Étapes

### 1️⃣ GitHub Account (2 min)
```
https://github.com/signup
→ Username, Email, Password
→ Vérifier email
```

### 2️⃣ GitHub Repo (1 min)
```
https://github.com/new
→ Nom: gdrh-app
→ Public
→ Create
```

### 3️⃣ Git Push (3 min)
Ouvrir PowerShell dans `d:\PROJET UNNIVERSITAIRE\GDRH`:
```powershell
git init
git add .
git commit -m "First"
git remote add origin https://github.com/USERNAME/gdrh-app.git
git branch -M main
git push -u origin main
# Username: USERNAME
# Password: TOKEN_GITHUB (voir notes)
```

### 4️⃣ PythonAnywhere Account (2 min)
```
https://www.pythonanywhere.com/pricing/
→ Create Beginner Account
→ Username, Email, Password
→ Vérifier email
```

### 5️⃣ Bash Console (1 min)
```
Dashboard → Consoles → Bash
```

### 6️⃣ Clone Code (2 min)
```bash
git clone https://github.com/USERNAME/gdrh-app.git
cd gdrh-app
```

### 7️⃣ Install & Init (5 min)
```bash
pip install -r requirements.txt
python run_setup.py
```

### 8️⃣ Create Web App (3 min)
```
Web → Add new web app
→ Manual configuration
→ Python 3.10
→ Accepter le chemin
```

### 9️⃣ Configure WSGI (2 min)
```
Web → WSGI file
→ Supprimer tout
→ Copier/coller le code ci-dessous
→ Save
```

WSGI Code:
```python
import sys
path = '/home/USERNAME/gdrh-app'
if path not in sys.path:
    sys.path.insert(0, path)
from wsgi import application
```

### 🔟 Reload & Test (1 min)
```
Web → 🟢 Reload
→ Ouvrir: https://USERNAME.pythonanywhere.com
```

---

## 🔑 Token GitHub (si demandé au push)

1. https://github.com/settings/tokens
2. "Generate new token (classic)"
3. Nom: PythonAnywhere
4. Cocher: repo
5. "Generate token"
6. **COPIER** le token
7. Coller dans PowerShell au lieu du password

---

## 📝 Notes Importantes

- Remplacez **USERNAME** par votre username GitHub
- Remplacez **USERNAME** par votre username PythonAnywhere
- Les deux peuvent être différents!
- Gardez vos passwords en sécurité!

---

## ✅ Vérification Finale

Ouvrir: `https://USERNAME.pythonanywhere.com`

Vous devriez voir:
- ✅ Page d'accueil avec logo
- ✅ 5 boutons de navigation
- ✅ Compteurs (0 ou +)
- ✅ Responsive sur téléphone

---

## ❌ Si ça ne marche pas

1. **502 Bad Gateway** → Reload (bouton vert)
2. **Pas de données** → `python run_setup.py` en Bash
3. **Autre erreur** → Voir TROUBLESHOOTING.md

---

## 🎊 Bravo!

Votre app est en ligne! 🚀

Partagez: `https://USERNAME.pythonanywhere.com`

---

## 📚 Docs Complètes

- **DEPLOY_SIMPLE.md** - Guide détaillé pas-à-pas
- **TROUBLESHOOTING.md** - Solutions aux erreurs
- **CHECKLIST.md** - Avant/après déploiement

---

**C'est tout! Bon courage! 💪**
