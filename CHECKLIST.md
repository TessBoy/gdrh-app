# ✅ Checklist Avant Déploiement sur PythonAnywhere

## Vérifications Locales

### Code
- [ ] `webapp.py` existe et contient l'objet Flask `app`
- [ ] `wsgi.py` existe à la racine du projet
- [ ] `app/models.py` définit tous les modèles (Employee, Position, Leave, Departure)
- [ ] `app/db.py` contient `init_db()` et `SessionLocal`
- [ ] `app/crud.py` contient toutes les fonctions CRUD
- [ ] `requirements.txt` a tous les packages (Flask, SQLAlchemy, etc.)

### Fichiers Templates
- [ ] `templates/base.html` existe
- [ ] `templates/index.html` existe
- [ ] `templates/employees.html` existe
- [ ] `templates/positions.html` existe
- [ ] `templates/leaves.html` existe
- [ ] `templates/departures.html` existe
- [ ] `templates/exports.html` existe
- [ ] `templates/add_*.html` existent (4 fichiers)

### Dossiers
- [ ] `app/` dossier existe avec `__init__.py`
- [ ] `templates/` dossier existe
- [ ] `data/` dossier existe
- [ ] `scripts/` dossier existe

### Git & GitHub
- [ ] `.gitignore` existe et ignore `data/hr.db`, `__pycache__/`, etc.
- [ ] Compte GitHub créé ✅
- [ ] Repo GitHub créé (`gdrh-app`) ✅
- [ ] Code uploadé sur GitHub avec `git push` ✅

### PythonAnywhere
- [ ] Compte PythonAnywhere créé ✅
- [ ] Code cloné dans PythonAnywhere ✅
- [ ] Dépendances installées avec `pip install -r requirements.txt` ✅
- [ ] BD créée avec `python run_setup.py` ✅
- [ ] Fichier WSGI configuré ✅
- [ ] App reloadée (bouton vert) ✅

---

## Test Local Avant Déploiement

Lancez votre app en local pour vérifier:

```bash
cd d:\PROJET UNNIVERSITAIRE\GDRH
python webapp.py
```

Allez sur: **http://localhost:5000**

### Checklist Test
- [ ] Page d'accueil s'affiche ✅
- [ ] Affiche les compteurs (0 ou plus)
- [ ] Navigation fonctionne (5 boutons)
- [ ] Pouvez ajouter un employé
- [ ] Pouvez voir la liste des employés
- [ ] Pouvez supprimer un employé
- [ ] Pouvez exporter JSON
- [ ] Pouvez exporter CSV ZIP
- [ ] Pouvez voir l'historique d'export
- [ ] Site responsive sur téléphone (même fenêtre, zoom out)

---

## Après Déploiement

### Test sur PythonAnywhere
Allez sur: `https://votreusername.pythonanywhere.com`

- [ ] Page d'accueil s'affiche
- [ ] Navigation fonctionne
- [ ] Pouvez ajouter des données
- [ ] Données persistentes (rafraîchir la page)
- [ ] Export fonctionne
- [ ] Site responsive

### Performance
- [ ] Page charge < 2 secondes
- [ ] Pas d'erreur 502
- [ ] Pas d'erreur 500

### Partage
- [ ] URL fonctionne sur autre navigateur
- [ ] URL fonctionne sur téléphone différent
- [ ] Responsive design OK sur mobile

---

## En Cas de Problème

### L'app ne se lance pas

1. Vérifier les **Error logs**:
   - PythonAnywhere → **Web** → **"Error log"**
   - Lire le message d'erreur

2. Vérifier le fichier WSGI:
   - Doit avoir: `from wsgi import application`
   - Chemin correct: `/home/votreusername/gdrh-app`

3. Vérifier les imports:
   - `app/models.py`, `app/db.py`, `app/crud.py` doivent exister

### Les données sont vides

Ouvrir Bash console dans PythonAnywhere:
```bash
cd /home/votreusername/gdrh-app
python run_setup.py
```

### L'app est lente

C'est normal sur le plan gratuit!
- Peut prendre quelques secondes
- Améliorer avec un plan payant (~5€/mois)

---

## 🎯 Votre application est prête! 🚀

Si tout est ✅, vous pouvez:

1. **Partager l'URL** avec vos collègues
2. **Ajouter des fonctionnalités**
3. **Améliorer le design**
4. **Ajouter des utilisateurs** (authentification)

---

## 📞 Support Rapide

| Problème | Solution |
|----------|----------|
| 502 Bad Gateway | Reload l'app (bouton vert) |
| Pas de données | `python run_setup.py` |
| Fichier WSGI incorrect | Voir Étape 7 du guide |
| Git auth failed | Utiliser un token GitHub |
| App trop lente | Plan payant ou optimiser code |

---

**Bonne chance! 🎊**
