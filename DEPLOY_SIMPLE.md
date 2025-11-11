# 📚 GUIDE SIMPLE: Déployer sur PythonAnywhere

## 🎯 Résumé en 5 étapes

1. ✅ Créer un compte GitHub
2. ✅ Créer un compte PythonAnywhere
3. ✅ Uploader votre code sur GitHub
4. ✅ Cloner le code dans PythonAnywhere
5. ✅ Configurer et lancer!

---

## 📝 ÉTAPE 1: Créer un compte GitHub

### 1a. Aller sur GitHub
- Ouvrez: **https://github.com/signup**
- Choisissez un **username** (ex: `tess2025`)
- Entrez votre **email**
- Créez un **password** fort
- Cliquez **"Create account"**

### 1b. Vérifier votre email
- Allez dans votre boîte email
- Cliquez le lien de vérification GitHub

---

## 🚀 ÉTAPE 2: Créer un repo GitHub

### 2a. Créer un nouveau repository
- Allez sur: **https://github.com/new**
- **Repository name**: `gdrh-app`
- **Description**: "Gestionnaire RH"
- Sélectionnez: **Public**
- ✅ **Create repository**

### 2b. Vous verrez une page avec des commandes
- **GARDEZ CETTE PAGE OUVERTE** ← Vous en aurez besoin!

---

## 💻 ÉTAPE 3: Uploader votre code sur GitHub

### 3a. Ouvrir PowerShell dans votre projet

1. Ouvrez l'explorateur Windows
2. Allez dans: `d:\PROJET UNNIVERSITAIRE\GDRH`
3. Cliquez sur la barre d'adresse (en haut)
4. Tapez: `powershell`
5. Appuyez sur **Entrée**

Vous devriez voir une fenêtre noire (PowerShell) qui s'ouvre.

### 3b. Configurer Git (première fois seulement)

Tapez ces commandes dans PowerShell:

```powershell
git config --global user.name "Votre Nom"
git config --global user.email "votre_email@gmail.com"
```

Remplacez:
- `Votre Nom` par votre nom réel
- `votre_email@gmail.com` par votre email

### 3c. Initialiser votre repo local

Toujours dans PowerShell:

```powershell
git init
```

### 3d. Ajouter tous les fichiers

```powershell
git add .
```

### 3e. Créer votre premier commit

```powershell
git commit -m "Initial commit: GRH App"
```

### 3f. Ajouter le lien vers GitHub

Remplacez `votreusername` par votre nom d'utilisateur GitHub (étape 2a):

```powershell
git remote add origin https://github.com/votreusername/gdrh-app.git
```

**Exemple:**
```powershell
git remote add origin https://github.com/tess2025/gdrh-app.git
```

### 3g. Renommer la branche principale

```powershell
git branch -M main
```

### 3h. Uploader sur GitHub

```powershell
git push -u origin main
```

**⚠️ Si une fenêtre demande vos identifiants:**
- **Username**: Votre username GitHub (ex: `tess2025`)
- **Password**: Créez un token! (voir ci-dessous)

#### 🔑 Créer un token GitHub (si demandé)

Si vous voyez: `"fatal: Invalid username or password"`

1. Allez sur: **https://github.com/settings/tokens**
2. Cliquez: **"Generate new token (classic)"**
3. Donnez un nom: `PythonAnywhere`
4. Cochez: **repo** (c'est le seul qui est coché)
5. Cliquez: **"Generate token"**
6. **COPIEZ** le token qui apparaît
7. Retour à PowerShell, collez ce token quand demandé

**Succès!** Vous devriez voir:
```
...
To https://github.com/votreusername/gdrh-app.git
 * [new branch]      main -> main
```

---

## 🎪 ÉTAPE 4: Créer un compte PythonAnywhere

### 4a. S'inscrire
- Allez sur: **https://www.pythonanywhere.com/pricing/**
- Cliquez: **"Create a Beginner account"** (gratuit)

### 4b. Créer votre compte
- **Username**: `votreusername` (ex: `tess2025`)
- **Email**: Votre email
- **Password**: Un mot de passe fort
- ✅ **I have read and agree...**
- Cliquez: **"Create a Beginner account"**

### 4c. Vérifier votre email
- Allez dans votre boîte email
- Confirmez votre compte PythonAnywhere

---

## 🔧 ÉTAPE 5: Configurer PythonAnywhere

### 5a. Aller au Dashboard
- Connectez-vous à: **https://www.pythonanywhere.com/login/**
- Vous voir votre **Dashboard**

### 5b. Ouvrir une Bash Console
1. Cliquez: **"Consoles"** (menu du haut)
2. Cliquez: **"Bash"** (nouvelle console)
3. Vous verrez un terminal

### 5c. Cloner votre code GitHub

Dans la console Bash, tapez:

```bash
git clone https://github.com/votreusername/gdrh-app.git
```

Remplacez `votreusername` par votre username GitHub.

**Vous verrez:**
```
Cloning into 'gdrh-app'...
...
done.
```

### 5d. Entrer dans le dossier

```bash
cd gdrh-app
```

### 5e. Installer les dépendances

```bash
pip install -r requirements.txt
```

**Attendez** que ça finisse (peut prendre 1-2 minutes).

### 5f. Créer la base de données

```bash
python run_setup.py
```

**Succès!** Vous verrez:
```
Database initialized!
Sample data inserted!
```

---

## 🌐 ÉTAPE 6: Créer l'application Web

### 6a. Aller dans "Web"
1. Cliquez: **"Web"** (menu du haut dans Dashboard)
2. Cliquez: **"Add a new web app"**

### 6b. Configurer l'app
1. Quand asked, choisissez: **"Manual configuration"**
2. Puis sélectionnez: **"Python 3.10"** (ou plus récent)
3. Cliquez: **"Next"**

### 6c. Garder le chemin par défaut
- Acceptez le chemin proposé
- Cliquez: **"Next"**

Vous verrez: `"Web app created successfully"`

---

## ⚙️ ÉTAPE 7: Configurer le fichier WSGI

### 7a. Allez dans "Web"
- Cliquez: **"Web"** (menu du haut)
- Vous verrez votre app listée

### 7b. Cliquer sur le fichier WSGI
Sous **"Code"** → cliquez sur le chemin du fichier WSGI:
```
/var/www/votreusername_pythonanywhere_com_wsgi.py
```

### 7c. Remplacer le contenu

Supprimez **TOUT** le contenu et remplacez par:

```python
import sys
path = '/home/votreusername/gdrh-app'
if path not in sys.path:
    sys.path.insert(0, path)

from wsgi import application
```

Remplacez `votreusername` par votre username PythonAnywhere!

### 7d. Sauvegarder
- Cliquez: **"Save"** (bouton vert en haut à droite)
- Vous verrez: `"File saved"`

---

## 🚀 ÉTAPE 8: Lancer l'application!

### 8a. Aller dans "Web"
- Cliquez: **"Web"** (menu du haut)

### 8b. Recharger l'app
- Trouvez le **gros bouton VERT** qui dit:
```
🟢 Reload votreusername.pythonanywhere.com
```
- Cliquez-le!

**Attendez 5 secondes...**

### 8c. Accéder à votre app!

Ouvrez votre navigateur et allez à:
```
https://votreusername.pythonanywhere.com
```

Remplacez `votreusername` par votre username!

**🎉 Bravo!** Votre app est maintenant en ligne!

---

## 📱 Tester sur téléphone

Depuis **n'importe quel appareil** sur internet, ouvrez:
```
https://votreusername.pythonanywhere.com
```

Vous verrez votre app responsive et mobile-friendly! 📱

---

## ❌ Ça ne marche pas?

### Erreur: "Invalid username or password" (Git)
→ Utilisez un **token GitHub** à la place du password (voir Étape 3h)

### Erreur: "502 Bad Gateway" (PythonAnywhere)
→ Cliquez le bouton "Reload" encore une fois

### L'app est vide (pas de données)
→ Ouvrez une Bash console et tapez:
```bash
cd /home/votreusername/gdrh-app
python run_setup.py
```

### Erreur dans les logs
→ Cliquez: **"Web"** → "Error log" pour voir le problème

---

## 📞 Support

Si vous êtes bloqué:
1. Vérifiez les **Error logs** (Web → Error log)
2. Lisez le message d'erreur attentivement
3. Allez sur: **https://www.pythonanywhere.com/help/**

---

## 🎊 Prochaines étapes

Maintenant que c'est en ligne:

1. ✅ Testez l'ajout d'un employé
2. ✅ Testez la suppression d'un poste
3. ✅ Testez l'export JSON/CSV
4. ✅ Partagez l'URL avec vos amis!

**Bonne chance! 🚀**
