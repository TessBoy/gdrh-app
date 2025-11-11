from datetime import date
from typing import List, Optional
from sqlalchemy.orm import Session
from . import models


def create_position(db: Session, title: str, description: Optional[str] = None) -> models.Position:
    pos = models.Position(title=title, description=description)
    db.add(pos)
    db.commit()
    db.refresh(pos)
    return pos


def get_positions(db: Session) -> List[models.Position]:
    return db.query(models.Position).order_by(models.Position.title).all()


def create_employee(db: Session, first_name: str, last_name: str, email: Optional[str] = None,
                    date_hired: Optional[date] = None, position_id: Optional[int] = None) -> models.Employee:
    emp = models.Employee(first_name=first_name, last_name=last_name, email=email,
                          date_hired=date_hired, position_id=position_id)
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp


def list_employees(db: Session) -> List[models.Employee]:
    return db.query(models.Employee).order_by(models.Employee.last_name).all()


def record_leave(db: Session, employee_id: int, start_date: date, end_date: date, reason: Optional[str] = None) -> models.Leave:
    leave = models.Leave(employee_id=employee_id, start_date=start_date, end_date=end_date, reason=reason)
    db.add(leave)
    db.commit()
    db.refresh(leave)
    return leave


def record_departure(db: Session, employee_id: int, date_of_departure: date, reason: Optional[str] = None) -> models.Departure:
    dep = models.Departure(employee_id=employee_id, date=date_of_departure, reason=reason)
    db.add(dep)
    db.commit()
    db.refresh(dep)
    return dep


def get_leaves(db: Session):
    return db.query(models.Leave).order_by(models.Leave.start_date.desc()).all()


def get_departures(db: Session):
    return db.query(models.Departure).order_by(models.Departure.date.desc()).all()


def delete_employee(db: Session, employee_id: int) -> bool:
    emp = db.query(models.Employee).filter(
        models.Employee.id == employee_id).first()
    if emp:
        db.delete(emp)
        db.commit()
        return True
    return False


def delete_position(db: Session, position_id: int) -> bool:
    pos = db.query(models.Position).filter(
        models.Position.id == position_id).first()
    if pos:
        db.delete(pos)
        db.commit()
        return True
    return False


def delete_leave(db: Session, leave_id: int) -> bool:
    leave = db.query(models.Leave).filter(
        models.Leave.id == leave_id).first()
    if leave:
        db.delete(leave)
        db.commit()
        return True
    return False


def delete_departure(db: Session, departure_id: int) -> bool:
    dep = db.query(models.Departure).filter(
        models.Departure.id == departure_id).first()
    if dep:
        db.delete(dep)
        db.commit()
        return True
    return False


def export_all(db: Session) -> dict:
    """Exporter toutes les données sous forme de dictionnaire sérialisable."""
    data = {
        "positions": [],
        "employees": [],
        "leaves": [],
        "departures": []
    }

    for p in db.query(models.Position).all():
        data["positions"].append({
            "id": p.id,
            "title": p.title,
            "description": p.description,
        })

    for e in db.query(models.Employee).all():
        data["employees"].append({
            "id": e.id,
            "first_name": e.first_name,
            "last_name": e.last_name,
            "email": e.email,
            "date_hired": e.date_hired.isoformat() if e.date_hired else None,
            "position_id": e.position_id,
        })

    for l in db.query(models.Leave).all():
        data["leaves"].append({
            "id": l.id,
            "employee_id": l.employee_id,
            "start_date": l.start_date.isoformat(),
            "end_date": l.end_date.isoformat(),
            "reason": l.reason,
            "created_at": l.created_at.isoformat() if l.created_at else None,
        })

    for d in db.query(models.Departure).all():
        data["departures"].append({
            "id": d.id,
            "employee_id": d.employee_id,
            "date": d.date.isoformat(),
            "reason": d.reason,
            "created_at": d.created_at.isoformat() if d.created_at else None,
        })

    return data


def export_all_csv_zip(db: Session, save_path: str | None = None) -> bytes:
    """Exporter toutes les tables en CSV, les zipper et retourner les octets.

    Si `save_path` est fourni, écrit l'archive ZIP sur le disque à ce chemin.
    Retourne les octets de l'archive ZIP.
    """
    import io
    import csv
    import zipfile

    files = {}

    # positions
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "title", "description"])
    for p in db.query(models.Position).all():
        writer.writerow([p.id, p.title or "", p.description or ""])
    files["positions.csv"] = out.getvalue().encode("utf-8")

    # employees
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "first_name", "last_name", "email", "date_hired", "position_id"])
    for e in db.query(models.Employee).all():
        writer.writerow([
            e.id,
            e.first_name or "",
            e.last_name or "",
            e.email or "",
            e.date_hired.isoformat() if e.date_hired else "",
            e.position_id or "",
        ])
    files["employees.csv"] = out.getvalue().encode("utf-8")

    # leaves
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "employee_id", "start_date", "end_date", "reason", "created_at"])
    for leave in db.query(models.Leave).all():
        writer.writerow([
            leave.id,
            leave.employee_id,
            leave.start_date.isoformat(),
            leave.end_date.isoformat(),
            leave.reason or "",
            leave.created_at.isoformat() if leave.created_at else "",
        ])
    files["leaves.csv"] = out.getvalue().encode("utf-8")

    # departures
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "employee_id", "date", "reason", "created_at"])
    for d in db.query(models.Departure).all():
        writer.writerow([
            d.id,
            d.employee_id,
            d.date.isoformat(),
            d.reason or "",
            d.created_at.isoformat() if d.created_at else "",
        ])
    files["departures.csv"] = out.getvalue().encode("utf-8")

    # create zip in memory
    import io as _io
    buf = _io.BytesIO()
    with zipfile.ZipFile(buf, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for name, content in files.items():
            zf.writestr(name, content)
    data_bytes = buf.getvalue()

    if save_path:
        # ensure directory exists
        import os
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, "wb") as f:
            f.write(data_bytes)

    return data_bytes
