from datetime import date

from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status
from pydantic import ValidationError

from app.schemas.request import RequestCreate, RequestUpdate
from app.services import request_service

router = APIRouter(prefix="/requests", tags=["requests"])

@router.get("")
def list_requests():
    return request_service.get_all_requests()


@router.get("/{request_id}")
def get_request(request_id: int):
    return request_service.get_request_by_id(request_id)

@router.post("", status_code=status.HTTP_201_CREATED)
def create_request(
    title: str = Form(...),
    type: str = Form(...),
    briefing: str = Form(...),
    due_date: date = Form(...),
    requester_name: str = Form(...),
    requester_email: str = Form(...),
    file: UploadFile | None = File(default=None),
):
    try:
        payload = RequestCreate(
            title=title,
            type=type,
            briefing=briefing,
            due_date=due_date,
            requester_name=requester_name,
            requester_email=requester_email,
        )
    except ValidationError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=exc.errors(),
        ) from exc
    return request_service.create_request(payload, file=file)

@router.patch("/{request_id}")
def update_request(request_id: int, payload: RequestUpdate):
    return request_service.update_request(request_id, payload)


@router.delete("/{request_id}")
def delete_request(request_id: int):
    return request_service.delete_request(request_id)