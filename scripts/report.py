"""Générer des rapports simples depuis la base."""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.db import SessionLocal, init_db
from app import crud
from tabulate import tabulate


def print_employees(db):
    emps = crud.list_employees(db)
    rows = []
    for e in emps:
        pos = e.position.title if e.position else "(aucun)"
        rows.append([e.id, f"{e.first_name} {e.last_name}", e.email or "", pos, str(e.date_hired)])
    print(tabulate(rows, headers=["ID", "Nom", "Email", "Poste", "Date embauche"]))


def print_leaves(db):
    leaves = crud.get_leaves(db)
    rows = [[l.id, l.employee_id, l.start_date, l.end_date, l.reason or ""] for l in leaves]
    print(tabulate(rows, headers=["ID", "Emp ID", "Debut", "Fin", "Raison"]))


def print_departures(db):
    deps = crud.get_departures(db)
    rows = [[d.id, d.employee_id, d.date, d.reason or ""] for d in deps]
    print(tabulate(rows, headers=["ID", "Emp ID", "Date", "Raison"]))


def main():
    init_db()
    db = SessionLocal()
    try:
        print("\n=== Employés ===")
        print_employees(db)
        print("\n=== Congés ===")
        print_leaves(db)
        print("\n=== Départs ===")
        print_departures(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
