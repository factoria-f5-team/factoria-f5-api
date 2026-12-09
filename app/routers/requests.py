from uuid import UUID

from fastapi import APIRouter, status

from app.schemas.request import RequestCreate, RequestUpdate
from app.services import request_service

router = APIRouter(prefix="/requests", tags=["requests"])


@router.get("")
def list_requests():
    return request_service.get_all_requests()


@router.get("/{request_id}")
def get_request(request_id: UUID):
    return request_service.get_request_by_id(request_id)


@router.post("", status_code=status.HTTP_201_CREATED)
def create_request(payload: RequestCreate):
    return request_service.create_request(payload)


@router.patch("/{request_id}")
def update_request(request_id: UUID, payload: RequestUpdate):
    return request_service.update_request(request_id, payload)


@router.delete("/{request_id}")
def delete_request(request_id: UUID):
    return request_service.delete_request(request_id)