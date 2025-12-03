from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    capacity_hours_per_week: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    capacity_hours_per_week: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    primary_contact_user_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadClients(BaseModel):
    primary_contact_user_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    client_id: Optional[int]=None
    project_name: Optional[str]=None
    status: Optional[str]=None
    budget_total: Optional[float]=None
    rate_type: Optional[str]=None
    due_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    client_id: Optional[int]=None
    project_name: Optional[str]=None
    status: Optional[str]=None
    budget_total: Optional[float]=None
    rate_type: Optional[str]=None
    due_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    task_name: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    estimated_hours: Optional[float]=None
    due_date: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    task_name: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    estimated_hours: Optional[float]=None
    due_date: Optional[Any]=None
    class Config:
        from_attributes = True


class TimeEntries(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    duration_minutes: Optional[int]=None
    is_billable: Optional[int]=None
    notes: Optional[str]=None


class ReadTimeEntries(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    duration_minutes: Optional[int]=None
    is_billable: Optional[int]=None
    notes: Optional[str]=None
    class Config:
        from_attributes = True


class Assets(BaseModel):
    project_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_url: Optional[str]=None
    version_number: Optional[int]=None
    asset_type: Optional[str]=None
    uploaded_at: Optional[Any]=None


class ReadAssets(BaseModel):
    project_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_url: Optional[str]=None
    version_number: Optional[int]=None
    asset_type: Optional[str]=None
    uploaded_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ClientUsers(BaseModel):
    client_id: int
    user_id: int


class ReadClientUsers(BaseModel):
    client_id: int
    user_id: int
    class Config:
        from_attributes = True


class Invoices(BaseModel):
    client_id: Optional[int]=None
    generated_by_user_id: Optional[int]=None
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    issue_date: Optional[Any]=None
    due_date: Optional[Any]=None


class ReadInvoices(BaseModel):
    client_id: Optional[int]=None
    generated_by_user_id: Optional[int]=None
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    issue_date: Optional[Any]=None
    due_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAssets(BaseModel):
    project_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_url: Optional[str]=None
    version_number: Optional[int]=None
    asset_type: Optional[str]=None
    uploaded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInvoices(BaseModel):
    client_id: Optional[int]=None
    generated_by_user_id: Optional[int]=None
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    issue_date: Optional[str]=None
    due_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    client_id: Optional[int]=None
    project_name: Optional[str]=None
    status: Optional[str]=None
    budget_total: Optional[Any]=None
    rate_type: Optional[str]=None
    due_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    capacity_hours_per_week: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInvoicesId(BaseModel):
    id: int = Field(...)
    client_id: Optional[int]=None
    generated_by_user_id: Optional[int]=None
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    issue_date: Optional[str]=None
    due_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutTimeEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    duration_minutes: Optional[int]=None
    is_billable: Optional[int]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    capacity_hours_per_week: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    client_id: Optional[int]=None
    project_name: Optional[str]=None
    status: Optional[str]=None
    budget_total: Optional[Any]=None
    rate_type: Optional[str]=None
    due_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostClientUsers(BaseModel):
    client_id: int = Field(...)
    user_id: int = Field(...)

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_url: Optional[str]=None
    version_number: Optional[int]=None
    asset_type: Optional[str]=None
    uploaded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    primary_contact_user_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: int = Field(...)
    primary_contact_user_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    task_name: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    estimated_hours: Optional[Any]=None
    due_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientUsersClientId(BaseModel):
    client_id: int = Field(...)
    user_id: int = Field(...)

    class Config:
        from_attributes = True



class PostTimeEntries(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    duration_minutes: Optional[int]=None
    is_billable: Optional[int]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    task_name: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    estimated_hours: Optional[Any]=None
    due_date: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTimeEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_time_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClientsIdQueryParams(BaseModel):
    """Query parameter validation for get_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClientUsersClientIdQueryParams(BaseModel):
    """Query parameter validation for get_client_users_client_id"""
    client_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTimeEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_time_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInvoicesIdQueryParams(BaseModel):
    """Query parameter validation for get_invoices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInvoicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_invoices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClientUsersClientIdQueryParams(BaseModel):
    """Query parameter validation for delete_client_users_client_id"""
    client_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
