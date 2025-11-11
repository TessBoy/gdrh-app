"""Application web Flask pour la gestion RH"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from flask import Flask, render_template, request, redirect, url_for, flash, make_response, send_from_directory
import json
import os
from datetime import datetime, date
from datetime import datetime, date
from app.db import SessionLocal, init_db
from app import crud

app = Flask(__name__, template_folder='templates')
app.secret_key = 'dev_secret_key_change_in_prod'


@app.before_request
def init_database():
    """Initialiser la BD au premier appel"""
    if not hasattr(app, 'db_initialized'):
        init_db()
        app.db_initialized = True


@app.route('/')
def index():
    """Page d'accueil"""
    db = SessionLocal()
    try:
        nb_employees = db.query(crud.models.Employee).count()
        nb_positions = db.query(crud.models.Position).count()
        nb_leaves = db.query(crud.models.Leave).count()
        nb_departures = db.query(crud.models.Departure).count()
        
        return render_template('index.html', 
                               nb_employees=nb_employees,
                               nb_positions=nb_positions,
                               nb_leaves=nb_leaves,
                               nb_departures=nb_departures)
    finally:
        db.close()


@app.route('/export')
def export_data():
    """Exporter toutes les données au format JSON téléchargeable."""
    db = SessionLocal()
    try:
        data = crud.export_all(db)
        content = json.dumps(data, ensure_ascii=False, indent=2)
        resp = make_response(content)
        resp.headers['Content-Type'] = 'application/json; charset=utf-8'
        filename = f"hr_export_{date.today().isoformat()}.json"
        resp.headers['Content-Disposition'] = f'attachment; filename={filename}'
        return resp
    finally:
        db.close()


@app.route('/export/csv')
def export_csv_zip():
    """Exporter toutes les tables au format CSV zippé et proposer le téléchargement.

    Le fichier est également sauvegardé dans `data/exports/`.
    """
    db = SessionLocal()
    try:
        now = datetime.now().strftime('%Y%m%d_%H%M%S')
        exports_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'data', 'exports'))
        os.makedirs(exports_dir, exist_ok=True)
        filename = f"hr_export_{now}.zip"
        save_path = os.path.join(exports_dir, filename)

        zip_bytes = crud.export_all_csv_zip(db, save_path=save_path)

        resp = make_response(zip_bytes)
        resp.headers['Content-Type'] = 'application/zip'
        resp.headers['Content-Disposition'] = f'attachment; filename={filename}'
        return resp
    finally:
        db.close()


@app.route('/exports')
def exports_history():
    """Afficher l'historique des fichiers d'export sauvegardés."""
    exports_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'data', 'exports'))
    os.makedirs(exports_dir, exist_ok=True)
    entries = []
    for fname in sorted(os.listdir(exports_dir), reverse=True):
        path = os.path.join(exports_dir, fname)
        if os.path.isfile(path):
            stat = os.stat(path)
            entries.append({
                'name': fname,
                'size': stat.st_size,
                'mtime': datetime.fromtimestamp(stat.st_mtime),
            })
    return render_template('exports.html', files=entries)


@app.route('/exports/download/<path:filename>')
def exports_download(filename):
    """Télécharger un fichier d'export existant."""
    exports_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'data', 'exports'))
    # send_from_directory protège des traversals
    return send_from_directory(exports_dir, filename, as_attachment=True)


@app.route('/exports/delete/<path:filename>', methods=['POST'])
def exports_delete(filename):
    """Supprimer un fichier d'export côté serveur."""
    exports_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'data', 'exports'))
    path = os.path.join(exports_dir, filename)
    if os.path.isfile(path):
        try:
            os.remove(path)
            flash(f'Fichier {filename} supprimé', 'success')
        except Exception as exc:
            flash(f'Erreur lors de la suppression: {exc}', 'error')
    else:
        flash('Fichier non trouvé', 'error')
    return redirect(url_for('exports_history'))


@app.route('/employees')
def list_employees():
    """Lister tous les employés"""
    db = SessionLocal()
    try:
        employees = crud.list_employees(db)
        return render_template('employees.html', employees=employees)
    finally:
        db.close()


@app.route('/employees/add', methods=['GET', 'POST'])
def add_employee():
    """Ajouter un employé"""
    db = SessionLocal()
    try:
        if request.method == 'POST':
            first_name = request.form.get('first_name')
            last_name = request.form.get('last_name')
            email = request.form.get('email') or None
            date_hired_str = request.form.get('date_hired')
            position_id = request.form.get('position_id') or None
            
            date_hired = None
            if date_hired_str:
                date_hired = datetime.strptime(date_hired_str, '%Y-%m-%d').date()
            
            if position_id:
                position_id = int(position_id)
            
            crud.create_employee(db, first_name, last_name, email, 
                                date_hired, position_id)
            flash(f'Employé {first_name} {last_name} ajouté', 'success')
            return redirect(url_for('list_employees'))
        
        positions = crud.get_positions(db)
        return render_template('add_employee.html', positions=positions)
    finally:
        db.close()


@app.route('/positions')
def list_positions():
    """Lister tous les postes"""
    db = SessionLocal()
    try:
        positions = crud.get_positions(db)
        return render_template('positions.html', positions=positions)
    finally:
        db.close()


@app.route('/positions/add', methods=['GET', 'POST'])
def add_position():
    """Ajouter un poste"""
    db = SessionLocal()
    try:
        if request.method == 'POST':
            title = request.form.get('title')
            description = request.form.get('description') or None
            crud.create_position(db, title, description)
            flash(f'Poste {title} ajouté', 'success')
            return redirect(url_for('list_positions'))
        return render_template('add_position.html')
    finally:
        db.close()


@app.route('/leaves')
def list_leaves():
    """Lister tous les congés"""
    db = SessionLocal()
    try:
        leaves = crud.get_leaves(db)
        return render_template('leaves.html', leaves=leaves)
    finally:
        db.close()


@app.route('/leaves/add', methods=['GET', 'POST'])
def add_leave():
    """Ajouter un congé"""
    db = SessionLocal()
    try:
        if request.method == 'POST':
            employee_id = int(request.form.get('employee_id'))
            start_date_str = request.form.get('start_date')
            end_date_str = request.form.get('end_date')
            reason = request.form.get('reason') or None
            
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            
            crud.record_leave(db, employee_id, start_date, end_date, reason)
            flash('Congé ajouté', 'success')
            return redirect(url_for('list_leaves'))
        
        employees = crud.list_employees(db)
        return render_template('add_leave.html', employees=employees)
    finally:
        db.close()


@app.route('/departures')
def list_departures():
    """Lister tous les départs"""
    db = SessionLocal()
    try:
        departures = crud.get_departures(db)
        return render_template('departures.html', departures=departures)
    finally:
        db.close()


@app.route('/departures/add', methods=['GET', 'POST'])
def add_departure():
    """Ajouter un départ"""
    db = SessionLocal()
    try:
        if request.method == 'POST':
            employee_id = int(request.form.get('employee_id'))
            date_str = request.form.get('date')
            reason = request.form.get('reason') or None
            
            date_departure = datetime.strptime(date_str, '%Y-%m-%d').date()
            crud.record_departure(db, employee_id, date_departure, reason)
            flash('Départ enregistré', 'success')
            return redirect(url_for('list_departures'))
        
        employees = crud.list_employees(db)
        return render_template('add_departure.html', employees=employees)
    finally:
        db.close()


@app.route('/employees/delete/<int:employee_id>', methods=['POST'])
def delete_employee(employee_id):
    """Supprimer un employé"""
    db = SessionLocal()
    try:
        if crud.delete_employee(db, employee_id):
            flash('Employé supprimé avec succès', 'success')
        else:
            flash('Employé non trouvé', 'error')
        return redirect(url_for('list_employees'))
    finally:
        db.close()


@app.route('/positions/delete/<int:position_id>', methods=['POST'])
def delete_position(position_id):
    """Supprimer un poste"""
    db = SessionLocal()
    try:
        if crud.delete_position(db, position_id):
            flash('Poste supprimé avec succès', 'success')
        else:
            flash('Poste non trouvé', 'error')
        return redirect(url_for('list_positions'))
    finally:
        db.close()


@app.route('/leaves/delete/<int:leave_id>', methods=['POST'])
def delete_leave(leave_id):
    """Supprimer un congé"""
    db = SessionLocal()
    try:
        if crud.delete_leave(db, leave_id):
            flash('Congé supprimé avec succès', 'success')
        else:
            flash('Congé non trouvé', 'error')
        return redirect(url_for('list_leaves'))
    finally:
        db.close()


@app.route('/departures/delete/<int:departure_id>', methods=['POST'])
def delete_departure(departure_id):
    """Supprimer un départ"""
    db = SessionLocal()
    try:
        if crud.delete_departure(db, departure_id):
            flash('Départ supprimé avec succès', 'success')
        else:
            flash('Départ non trouvé', 'error')
        return redirect(url_for('list_departures'))
    finally:
        db.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
