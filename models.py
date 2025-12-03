from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    capacity_hours_per_week = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Clients(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True, autoincrement=True )
    primary_contact_user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    contact_email = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    project_name = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    budget_total = Column(Float, primary_key=False )
    rate_type = Column(String, primary_key=False )
    due_date = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    assigned_user_id = Column(Integer, primary_key=False )
    task_name = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    priority = Column(String, primary_key=False )
    estimated_hours = Column(Float, primary_key=False )
    due_date = Column(DateTime, primary_key=False )


class TimeEntries(Base):
    __tablename__ = 'time_entries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    task_id = Column(Integer, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    end_time = Column(DateTime, primary_key=False )
    duration_minutes = Column(Integer, primary_key=False )
    is_billable = Column(Integer, primary_key=False )
    notes = Column(String, primary_key=False )


class Assets(Base):
    __tablename__ = 'assets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    uploaded_by_user_id = Column(Integer, primary_key=False )
    file_name = Column(String, primary_key=False )
    file_url = Column(String, primary_key=False )
    version_number = Column(Integer, primary_key=False )
    asset_type = Column(String, primary_key=False )
    uploaded_at = Column(DateTime, primary_key=False )


class ClientUsers(Base):
    __tablename__ = 'client_users'
    client_id = Column(Integer, primary_key=True )
    user_id = Column(Integer, primary_key=True )


class Invoices(Base):
    __tablename__ = 'invoices'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    generated_by_user_id = Column(Integer, primary_key=False )
    invoice_number = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    total_amount = Column(Float, primary_key=False )
    issue_date = Column(DateTime, primary_key=False )
    due_date = Column(DateTime, primary_key=False )


