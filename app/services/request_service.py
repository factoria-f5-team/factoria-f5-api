from datetime import date
from uuid import UUID

from fastapi import HTTPException, UploadFile, status

from app.database.connection import get_connection
from app.repositories import request_repository
from app.schemas.request import RequestCreate, RequestUpdate
from app.services.cloudinary_service import delete_file, upload_file


def create_request(payload: RequestCreate, file: UploadFile | None = None) -> dict:
    if payload.due_date < date.today():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="due_date cannot be in the past",
        )

    image_url: str | None = None
    image_public_id: str | None = None

    if file is not None and file.filename:
        uploaded = upload_file(file, folder="factoria-f5/requests")
        image_url = uploaded["url"]
        image_public_id = uploaded["public_id"]

    data = {
        "title": payload.title.strip(),
        "type": payload.type.strip(),
        "briefing": payload.briefing.strip(),
        "due_date": payload.due_date,
        "requester_name": payload.requester_name.strip(),
        "requester_email": payload.requester_email.strip().lower(),
        "image_url": image_url,
        "image_public_id": image_public_id,
        "status": "pending",
        "assignee_id": None,
    }

    try:
        with get_connection() as conn:
            created = request_repository.insert_request(conn, data)
    except Exception:
        if image_public_id:
            delete_file(image_public_id)
        raise

    if created is None and image_public_id:
        delete_file(image_public_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not create request",
        )

    return created


def get_all_requests() -> list[dict]:
    with get_connection() as conn:
        return request_repository.fetch_all_requests(conn)


def get_request_by_id(request_id: UUID) -> dict:
    with get_connection() as conn:
        row = request_repository.fetch_request_by_id(conn, request_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Request not found")
    return row


def update_request(request_id: UUID, payload: RequestUpdate) -> dict:
    changes: dict = {}

    if payload.title is not None:
        changes["title"] = payload.title.strip()
    if payload.type is not None:
        changes["type"] = payload.type.strip()
    if payload.briefing is not None:
        changes["briefing"] = payload.briefing.strip()
    if payload.due_date is not None:
        if payload.due_date < date.today():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="due_date cannot be in the past",
            )
        changes["due_date"] = payload.due_date
    if payload.requester_name is not None:
        changes["requester_name"] = payload.requester_name.strip()
    if payload.requester_email is not None:
        changes["requester_email"] = payload.requester_email.strip().lower()
    if payload.image_url is not None:
        changes["image_url"] = payload.image_url
    if payload.image_public_id is not None:
        changes["image_public_id"] = payload.image_public_id
    if payload.status is not None:
        changes["status"] = payload.status
    if payload.assignee_id is not None:
        changes["assignee_id"] = payload.assignee_id

    if not changes:
        raise HTTPException(status_code=422, detail="No fields provided to update")

    with get_connection() as conn:
        updated = request_repository.update_request_row(conn, request_id, changes)

    if updated is None:
        raise HTTPException(status_code=404, detail="Request not found")
    return updated


def delete_request(request_id: UUID) -> dict:
    with get_connection() as conn:
        deleted = request_repository.delete_request_row(conn, request_id)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Request not found")

    if deleted.get("image_public_id"):
        delete_file(deleted["image_public_id"])

    return {"message": "Request deleted", "id": deleted["id"]}