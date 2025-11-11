"""
WSGI configuration file for PythonAnywhere deployment.
This file is required by PythonAnywhere to run your Flask application.
"""
import sys
import os
from app.db import init_db
from webapp import app

# Get the project directory
project_dir = os.path.dirname(os.path.abspath(__file__))

# Add project directory to Python path
if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

# Initialize the database
init_db()

# PythonAnywhere specifically looks for an object named 'application'
application = app
