from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_invoices(db: Session):

    query = db.query(models.Invoices)

    invoices_all = query.all()
    invoices_all = (
        [new_data.to_dict() for new_data in invoices_all]
        if invoices_all
        else invoices_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_all": invoices_all},
    }
    return res


async def post_assets(db: Session, raw_data: schemas.PostAssets):
    project_id: int = raw_data.project_id
    uploaded_by_user_id: int = raw_data.uploaded_by_user_id
    file_name: str = raw_data.file_name
    file_url: str = raw_data.file_url
    version_number: int = raw_data.version_number
    asset_type: str = raw_data.asset_type
    uploaded_at: str = convert_to_datetime(raw_data.uploaded_at)

    record_to_be_added = {
        "file_url": file_url,
        "file_name": file_name,
        "asset_type": asset_type,
        "project_id": project_id,
        "uploaded_at": uploaded_at,
        "version_number": version_number,
        "uploaded_by_user_id": uploaded_by_user_id,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_inserted_record": assets_inserted_record},
    }
    return res


async def post_invoices(db: Session, raw_data: schemas.PostInvoices):
    client_id: int = raw_data.client_id
    generated_by_user_id: int = raw_data.generated_by_user_id
    invoice_number: str = raw_data.invoice_number
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    issue_date: str = convert_to_datetime(raw_data.issue_date)
    due_date: str = convert_to_datetime(raw_data.due_date)

    record_to_be_added = {
        "status": status,
        "due_date": due_date,
        "client_id": client_id,
        "issue_date": issue_date,
        "total_amount": total_amount,
        "invoice_number": invoice_number,
        "generated_by_user_id": generated_by_user_id,
    }
    new_invoices = models.Invoices(**record_to_be_added)
    db.add(new_invoices)
    db.commit()
    db.refresh(new_invoices)
    invoices_inserted_record = new_invoices.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_inserted_record": invoices_inserted_record},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    client_id: int = raw_data.client_id
    project_name: str = raw_data.project_name
    status: str = raw_data.status
    budget_total: float = raw_data.budget_total
    rate_type: str = raw_data.rate_type
    due_date: str = convert_to_datetime(raw_data.due_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "due_date": due_date,
        "client_id": client_id,
        "rate_type": rate_type,
        "created_at": created_at,
        "budget_total": budget_total,
        "project_name": project_name,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    capacity_hours_per_week: int = raw_data.capacity_hours_per_week
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "password_hash": password_hash,
        "capacity_hours_per_week": capacity_hours_per_week,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_invoices_id(db: Session, raw_data: schemas.PutInvoicesId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    generated_by_user_id: int = raw_data.generated_by_user_id
    invoice_number: str = raw_data.invoice_number
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    issue_date: str = convert_to_datetime(raw_data.issue_date)
    due_date: str = convert_to_datetime(raw_data.due_date)

    query = db.query(models.Invoices)
    query = query.filter(and_(models.Invoices.id == id))
    invoices_edited_record = query.first()

    if invoices_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "due_date": due_date,
            "client_id": client_id,
            "issue_date": issue_date,
            "total_amount": total_amount,
            "invoice_number": invoice_number,
            "generated_by_user_id": generated_by_user_id,
        }.items():
            setattr(invoices_edited_record, key, value)

        db.commit()
        db.refresh(invoices_edited_record)

        invoices_edited_record = (
            invoices_edited_record.to_dict()
            if hasattr(invoices_edited_record, "to_dict")
            else vars(invoices_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_edited_record": invoices_edited_record},
    }
    return res


async def get_time_entries_id(db: Session, id: int):

    query = db.query(models.TimeEntries)
    query = query.filter(and_(models.TimeEntries.id == id))

    time_entries_one = query.first()

    time_entries_one = (
        (
            time_entries_one.to_dict()
            if hasattr(time_entries_one, "to_dict")
            else vars(time_entries_one)
        )
        if time_entries_one
        else time_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_entries_one": time_entries_one},
    }
    return res


async def put_time_entries_id(db: Session, raw_data: schemas.PutTimeEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    duration_minutes: int = raw_data.duration_minutes
    is_billable: int = raw_data.is_billable
    notes: str = raw_data.notes

    query = db.query(models.TimeEntries)
    query = query.filter(and_(models.TimeEntries.id == id))
    time_entries_edited_record = query.first()

    if time_entries_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "task_id": task_id,
            "user_id": user_id,
            "end_time": end_time,
            "start_time": start_time,
            "is_billable": is_billable,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(time_entries_edited_record, key, value)

        db.commit()
        db.refresh(time_entries_edited_record)

        time_entries_edited_record = (
            time_entries_edited_record.to_dict()
            if hasattr(time_entries_edited_record, "to_dict")
            else vars(time_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_entries_edited_record": time_entries_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    capacity_hours_per_week: int = raw_data.capacity_hours_per_week
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "password_hash": password_hash,
            "capacity_hours_per_week": capacity_hours_per_week,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    project_name: str = raw_data.project_name
    status: str = raw_data.status
    budget_total: float = raw_data.budget_total
    rate_type: str = raw_data.rate_type
    due_date: str = convert_to_datetime(raw_data.due_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "due_date": due_date,
            "client_id": client_id,
            "rate_type": rate_type,
            "created_at": created_at,
            "budget_total": budget_total,
            "project_name": project_name,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def post_client_users(db: Session, raw_data: schemas.PostClientUsers):
    client_id: int = raw_data.client_id
    user_id: int = raw_data.user_id

    record_to_be_added = {"user_id": user_id, "client_id": client_id}
    new_client_users = models.ClientUsers(**record_to_be_added)
    db.add(new_client_users)
    db.commit()
    db.refresh(new_client_users)
    client_users_inserted_record = new_client_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"client_users_inserted_record": client_users_inserted_record},
    }
    return res


async def get_assets(db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_all": assets_all},
    }
    return res


async def put_assets_id(db: Session, raw_data: schemas.PutAssetsId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    uploaded_by_user_id: int = raw_data.uploaded_by_user_id
    file_name: str = raw_data.file_name
    file_url: str = raw_data.file_url
    version_number: int = raw_data.version_number
    asset_type: str = raw_data.asset_type
    uploaded_at: str = convert_to_datetime(raw_data.uploaded_at)

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "file_url": file_url,
            "file_name": file_name,
            "asset_type": asset_type,
            "project_id": project_id,
            "uploaded_at": uploaded_at,
            "version_number": version_number,
            "uploaded_by_user_id": uploaded_by_user_id,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()
        db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_edited_record": assets_edited_record},
    }
    return res


async def delete_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_deleted": assets_deleted},
    }
    return res


async def get_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    primary_contact_user_id: int = raw_data.primary_contact_user_id
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    phone: str = raw_data.phone
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "status": status,
        "created_at": created_at,
        "contact_email": contact_email,
        "primary_contact_user_id": primary_contact_user_id,
    }
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def put_clients_id(db: Session, raw_data: schemas.PutClientsId):
    id: int = raw_data.id
    primary_contact_user_id: int = raw_data.primary_contact_user_id
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    phone: str = raw_data.phone
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "status": status,
            "created_at": created_at,
            "contact_email": contact_email,
            "primary_contact_user_id": primary_contact_user_id,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def delete_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    assigned_user_id: int = raw_data.assigned_user_id
    task_name: str = raw_data.task_name
    status: str = raw_data.status
    priority: str = raw_data.priority
    estimated_hours: float = raw_data.estimated_hours
    due_date: str = convert_to_datetime(raw_data.due_date)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "due_date": due_date,
            "priority": priority,
            "task_name": task_name,
            "project_id": project_id,
            "estimated_hours": estimated_hours,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_client_users(db: Session):

    query = db.query(models.ClientUsers)

    client_users_all = query.all()
    client_users_all = (
        [new_data.to_dict() for new_data in client_users_all]
        if client_users_all
        else client_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"client_users_all": client_users_all},
    }
    return res


async def get_client_users_client_id(db: Session, client_id: int):

    query = db.query(models.ClientUsers)
    query = query.filter(and_(models.ClientUsers.client_id == client_id))

    client_users_one = query.first()

    client_users_one = (
        (
            client_users_one.to_dict()
            if hasattr(client_users_one, "to_dict")
            else vars(client_users_one)
        )
        if client_users_one
        else client_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"client_users_one": client_users_one},
    }
    return res


async def delete_time_entries_id(db: Session, id: int):

    query = db.query(models.TimeEntries)
    query = query.filter(and_(models.TimeEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        time_entries_deleted = record_to_delete.to_dict()
    else:
        time_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_entries_deleted": time_entries_deleted},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_client_users_client_id(
    db: Session, raw_data: schemas.PutClientUsersClientId
):
    client_id: int = raw_data.client_id
    user_id: int = raw_data.user_id

    query = db.query(models.ClientUsers)
    query = query.filter(and_(models.ClientUsers.client_id == client_id))
    client_users_edited_record = query.first()

    if client_users_edited_record:
        for key, value in {"user_id": user_id, "client_id": client_id}.items():
            setattr(client_users_edited_record, key, value)

        db.commit()
        db.refresh(client_users_edited_record)

        client_users_edited_record = (
            client_users_edited_record.to_dict()
            if hasattr(client_users_edited_record, "to_dict")
            else vars(client_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"client_users_edited_record": client_users_edited_record},
    }
    return res


async def get_invoices_id(db: Session, id: int):

    query = db.query(models.Invoices)
    query = query.filter(and_(models.Invoices.id == id))

    invoices_one = query.first()

    invoices_one = (
        (
            invoices_one.to_dict()
            if hasattr(invoices_one, "to_dict")
            else vars(invoices_one)
        )
        if invoices_one
        else invoices_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_one": invoices_one},
    }
    return res


async def delete_invoices_id(db: Session, id: int):

    query = db.query(models.Invoices)
    query = query.filter(and_(models.Invoices.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        invoices_deleted = record_to_delete.to_dict()
    else:
        invoices_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_deleted": invoices_deleted},
    }
    return res


async def get_time_entries(db: Session):

    query = db.query(models.TimeEntries)

    time_entries_all = query.all()
    time_entries_all = (
        [new_data.to_dict() for new_data in time_entries_all]
        if time_entries_all
        else time_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_entries_all": time_entries_all},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def post_time_entries(db: Session, raw_data: schemas.PostTimeEntries):
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    duration_minutes: int = raw_data.duration_minutes
    is_billable: int = raw_data.is_billable
    notes: str = raw_data.notes

    record_to_be_added = {
        "notes": notes,
        "task_id": task_id,
        "user_id": user_id,
        "end_time": end_time,
        "start_time": start_time,
        "is_billable": is_billable,
        "duration_minutes": duration_minutes,
    }
    new_time_entries = models.TimeEntries(**record_to_be_added)
    db.add(new_time_entries)
    db.commit()
    db.refresh(new_time_entries)
    time_entries_inserted_record = new_time_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_entries_inserted_record": time_entries_inserted_record},
    }
    return res


async def delete_client_users_client_id(db: Session, client_id: int):

    query = db.query(models.ClientUsers)
    query = query.filter(and_(models.ClientUsers.client_id == client_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        client_users_deleted = record_to_delete.to_dict()
    else:
        client_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"client_users_deleted": client_users_deleted},
    }
    return res


async def get_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_one": assets_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    project_id: int = raw_data.project_id
    assigned_user_id: int = raw_data.assigned_user_id
    task_name: str = raw_data.task_name
    status: str = raw_data.status
    priority: str = raw_data.priority
    estimated_hours: float = raw_data.estimated_hours
    due_date: str = convert_to_datetime(raw_data.due_date)

    record_to_be_added = {
        "status": status,
        "due_date": due_date,
        "priority": priority,
        "task_name": task_name,
        "project_id": project_id,
        "estimated_hours": estimated_hours,
        "assigned_user_id": assigned_user_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res
