#!/usr/bin/env python
"""
Vérification pré-déploiement de l'application GRH.
Exécutez ce script pour vérifier que tout est prêt avant de déployer.
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """Vérifie qu'un fichier existe"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {filepath}")
    return exists

def check_dir_exists(dirpath, description):
    """Vérifie qu'un dossier existe"""
    exists = os.path.isdir(dirpath)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {dirpath}")
    return exists

def check_imports():
    """Vérifie que les imports fonctionnent"""
    print("\n📦 Vérification des imports...")
    
    try:
        from flask import Flask
        print("✅ Flask importable")
    except ImportError:
        print("❌ Flask non installé. Exécutez: pip install -r requirements.txt")
        return False
    
    try:
        from sqlalchemy import create_engine
        print("✅ SQLAlchemy importable")
    except ImportError:
        print("❌ SQLAlchemy non installé. Exécutez: pip install -r requirements.txt")
        return False
    
    try:
        from app.db import init_db, SessionLocal
        print("✅ app.db importable")
    except ImportError as e:
        print(f"❌ app.db non importable: {e}")
        return False
    
    try:
        from app.models import Employee, Position, Leave, Departure
        print("✅ app.models importable")
    except ImportError as e:
        print(f"❌ app.models non importable: {e}")
        return False
    
    try:
        from app.crud import create_employee
        print("✅ app.crud importable")
    except ImportError as e:
        print(f"❌ app.crud non importable: {e}")
        return False
    
    try:
        from webapp import app
        print("✅ webapp importable (objet Flask trouvé)")
    except ImportError as e:
        print(f"❌ webapp non importable: {e}")
        return False
    
    return True

def check_templates():
    """Vérifie que les templates existent"""
    print("\n📄 Vérification des templates...")
    
    templates_dir = "templates"
    if not os.path.isdir(templates_dir):
        print(f"❌ Dossier {templates_dir} n'existe pas!")
        return False
    
    required_templates = [
        "base.html",
        "index.html",
        "employees.html",
        "positions.html",
        "leaves.html",
        "departures.html",
        "exports.html",
        "add_employee.html",
        "add_position.html",
        "add_leave.html",
        "add_departure.html",
    ]
    
    all_exist = True
    for template in required_templates:
        path = os.path.join(templates_dir, template)
        exists = os.path.exists(path)
        status = "✅" if exists else "❌"
        print(f"{status} {template}")
        all_exist = all_exist and exists
    
    return all_exist

def check_database():
    """Vérifie la base de données"""
    print("\n🗄️  Vérification de la base de données...")
    
    db_path = "data/hr.db"
    if os.path.exists(db_path):
        size = os.path.getsize(db_path)
        print(f"✅ Base de données existe ({size} bytes)")
        return True
    else:
        print(f"⚠️  Base de données n'existe pas: {db_path}")
        print("   (Elle sera créée automatiquement au premier lancement)")
        return True  # Pas une erreur, elle sera créée

def check_requirements():
    """Vérifie le fichier requirements.txt"""
    print("\n📋 Vérification de requirements.txt...")
    
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt n'existe pas!")
        return False
    
    with open("requirements.txt", "r") as f:
        content = f.read()
    
    required = ["Flask", "SQLAlchemy"]
    all_found = True
    
    for package in required:
        if package in content:
            print(f"✅ {package} trouvé dans requirements.txt")
        else:
            print(f"❌ {package} MANQUANT dans requirements.txt")
            all_found = False
    
    return all_found

def check_wsgi():
    """Vérifie le fichier wsgi.py"""
    print("\n⚙️  Vérification de wsgi.py...")
    
    if not os.path.exists("wsgi.py"):
        print("❌ wsgi.py n'existe pas! (REQUIS pour PythonAnywhere)")
        return False
    
    with open("wsgi.py", "r") as f:
        content = f.read()
    
    if "from webapp import app" in content or "from webapp import app" in content:
        print("✅ wsgi.py importe l'app Flask correctement")
    else:
        print("❌ wsgi.py ne semble pas importer l'app Flask")
        return False
    
    if "application = app" in content:
        print("✅ wsgi.py définit 'application' correctement")
    else:
        print("❌ wsgi.py ne définit pas 'application'")
        return False
    
    return True

def check_gitignore():
    """Vérifie le fichier .gitignore"""
    print("\n🔒 Vérification de .gitignore...")
    
    if not os.path.exists(".gitignore"):
        print("⚠️  .gitignore n'existe pas (non grave, mais recommandé)")
        return True
    
    with open(".gitignore", "r") as f:
        content = f.read()
    
    important = ["*.db", "__pycache__", "data/exports"]
    all_found = True
    
    for item in important:
        if item in content:
            print(f"✅ {item} est ignoré")
        else:
            print(f"⚠️  {item} n'est pas ignoré")
            all_found = all_found  # Pas une erreur critique
    
    return True

def main():
    """Exécute toutes les vérifications"""
    print("=" * 60)
    print("🔍 VÉRIFICATION PRÉ-DÉPLOIEMENT - APPLICATION GRH")
    print("=" * 60)
    
    checks = [
        ("Fichiers essentiels", [
            ("wsgi.py", "Fichier WSGI (PythonAnywhere)"),
            ("webapp.py", "Application Flask"),
            ("requirements.txt", "Dépendances Python"),
            ("DEPLOYMENT.md", "Guide de déploiement"),
        ]),
        ("Dossiers", [
            ("app", "Dossier des modèles"),
            ("templates", "Dossier des templates"),
            ("data", "Dossier des données"),
        ]),
        ("Modules Python", [
            ("app/models.py", "Modèles de données"),
            ("app/db.py", "Initialisation DB"),
            ("app/crud.py", "Opérations CRUD"),
        ]),
    ]
    
    all_ok = True
    
    # Vérifier les fichiers
    print("\n📁 Vérification des fichiers...")
    for filepath, desc in checks[0][1]:
        ok = check_file_exists(filepath, desc)
        all_ok = all_ok and ok
    
    # Vérifier les dossiers
    print("\n📂 Vérification des dossiers...")
    for dirpath, desc in checks[1][1]:
        ok = check_dir_exists(dirpath, desc)
        all_ok = all_ok and ok
    
    # Vérifier les modules
    print("\n📦 Vérification des modules...")
    for filepath, desc in checks[2][1]:
        ok = check_file_exists(filepath, desc)
        all_ok = all_ok and ok
    
    # Vérifications avancées
    all_ok = check_imports() and all_ok
    all_ok = check_templates() and all_ok
    all_ok = check_database() and all_ok
    all_ok = check_requirements() and all_ok
    all_ok = check_wsgi() and all_ok
    all_ok = check_gitignore() and all_ok
    
    # Résumé final
    print("\n" + "=" * 60)
    if all_ok:
        print("✅ TOUT EST OK! Vous pouvez déployer sur PythonAnywhere!")
        print("=" * 60)
        print("\nProchaines étapes:")
        print("1. Lire DEPLOYMENT.md ou QUICK_START.md")
        print("2. Créer un compte GitHub")
        print("3. Uploader votre code avec 'git push'")
        print("4. Créer un compte PythonAnywhere")
        print("5. Suivre le guide de déploiement")
        return 0
    else:
        print("❌ Des erreurs ont été détectées!")
        print("=" * 60)
        print("\nVeuillez corriger les problèmes marqués ❌ avant de déployer.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
