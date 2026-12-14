from datetime import date
from uuid import UUID
from fastapi import UploadFile

from app.database.connection import get_connection
from app.exceptions import AppError, DomainValidationError, NotFoundError
from app.repositories import request_repository
from app.schemas.request import RequestCreate, RequestUpdate
from app.services.cloudinary_service import delete_file, upload_file

STRIP_FIELDS = ("title", "type", "briefing", "requester_name")
FIELD_RULES = {
    **{k: str.strip for k in STRIP_FIELDS},
    "requester_email": lambda v: v.strip().lower(),
    "due_date": lambda v: _check_due_date(v),
}


def _check_due_date(due_date: date) -> date:
    if due_date < date.today():
        raise DomainValidationError("due_date cannot be in the past")
    return due_date


def create_request(payload: RequestCreate, file: UploadFile | None = None) -> dict:
    _check_due_date(payload.due_date)
    uploaded = (
        upload_file(file, folder="factoria-f5/requests")
        if file and file.filename
        else None
    )
    public_id = uploaded["public_id"] if uploaded else None

    data = {
        **{k: getattr(payload, k).strip() for k in STRIP_FIELDS},
        "due_date": payload.due_date,
        "requester_email": payload.requester_email.strip().lower(),
        "image_url": uploaded["url"] if uploaded else None,
        "image_public_id": public_id,
        "status": "pending",
        "assignee_id": None,
    }

    try:
        with get_connection() as conn:
            created = request_repository.insert_request(conn, data)
    except Exception:
        if public_id:
            delete_file(public_id)
        raise

    if created is None:
        if public_id:
            delete_file(public_id)
        raise AppError("Could not create request", status_code=500)
    return created


def get_all_requests() -> list[dict]:
    with get_connection() as conn:
        return request_repository.fetch_all_requests(conn)


def get_request_by_id(request_id: UUID) -> dict:
    with get_connection() as conn:
        row = request_repository.fetch_request_by_id(conn, request_id)
    if row is None:
        raise NotFoundError("Request not found")
    return row


def update_request(request_id: UUID, payload: RequestUpdate) -> dict:
    changes = {
        k: FIELD_RULES[k](v) if k in FIELD_RULES else v
        for k, v in payload.model_dump(exclude_unset=True).items()
        if v is not None
    }
    if not changes:
        raise DomainValidationError("No fields provided to update")

    with get_connection() as conn:
        updated = request_repository.update_request_row(conn, request_id, changes)
    if updated is None:
        raise NotFoundError("Request not found")
    return updated


def delete_request(request_id: UUID) -> dict:
    with get_connection() as conn:
        deleted = request_repository.delete_request_row(conn, request_id)
    if deleted is None:
        raise NotFoundError("Request not found")
    if deleted.get("image_public_id"):
        delete_file(deleted["image_public_id"])
    return {"message": "Request deleted", "id": deleted["id"]}