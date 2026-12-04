from fastapi import APIRouter, status

from app.schemas.team_member import (
    TeamMemberCreate,
    TeamMemberResponse,
    TeamMemberUpdate,
)
from app.services import team_member_service

router = APIRouter(prefix="/team-members", tags=["team_members"])


@router.get("", response_model=list[TeamMemberResponse])
def list_team_members():
    return team_member_service.get_all_team_members()


@router.get("/{member_id}", response_model=TeamMemberResponse)
def retrieve_team_member(member_id: int):
    return team_member_service.get_team_member_by_id(member_id)


@router.post("", response_model=TeamMemberResponse, status_code=status.HTTP_201_CREATED)
def create_team_member(payload: TeamMemberCreate):
    return team_member_service.create_team_member(payload)


@router.patch("/{member_id}", response_model=TeamMemberResponse)
def update_team_member(member_id: int, payload: TeamMemberUpdate):
    return team_member_service.update_team_member(member_id, payload)


@router.delete("/{member_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_team_member(member_id: int):
    team_member_service.delete_team_member(member_id)