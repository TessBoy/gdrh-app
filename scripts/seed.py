"""Peupler la base avec des exemples."""
from datetime import date
from app.db import SessionLocal, init_db
from app import crud


def run_seed():
    init_db()
    db = SessionLocal()
    try:
        # positions
        dev = crud.create_position(db, "Developpeur", "Dev fullstack")
        hr = crud.create_position(db, "RH", "Ressources Humaines")

        # employees
        e1 = crud.create_employee(db, "Alice", "Dupont", "alice@example.com",
                                  date_hired=date(2020, 5, 1), position_id=dev.id)
        e2 = crud.create_employee(db, "Mohamed", "K", "mohamed@example.com",
                                  date_hired=date(2019, 8, 15), position_id=hr.id)

        # leaves
        crud.record_leave(db, e1.id, date(2025, 12, 20), date(2025, 12, 31), "Congés de fin d'année")

        # departure
        crud.record_departure(db, e2.id, date(2025, 6, 30), "Fin de contrat")

        print("Seed terminé.")
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
