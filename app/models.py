from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .db import Base
from datetime import datetime


class Position(Base):
    __tablename__ = "positions"

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)

    employees = relationship("Employee", back_populates="position")

    def __repr__(self):
        return f"<Position(id={self.id}, title={self.title})>"


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(120), nullable=True, unique=True)
    date_hired = Column(Date, nullable=True)
    position_id = Column(Integer, ForeignKey("positions.id"), nullable=True)

    position = relationship("Position", back_populates="employees")
    leaves = relationship("Leave", back_populates="employee", cascade="all, delete-orphan")
    departures = relationship("Departure", back_populates="employee", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Employee(id={self.id}, name={self.first_name} {self.last_name})>"


class Leave(Base):
    __tablename__ = "leaves"

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    employee = relationship("Employee", back_populates="leaves")

    def __repr__(self):
        return f"<Leave(id={self.id}, emp={self.employee_id}, {self.start_date} -> {self.end_date})>"


class Departure(Base):
    __tablename__ = "departures"

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    date = Column(Date, nullable=False)
    reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    employee = relationship("Employee", back_populates="departures")

    def __repr__(self):
        return f"<Departure(id={self.id}, emp={self.employee_id}, date={self.date})>"
