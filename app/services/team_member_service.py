from fastapi import HTTPException, status
from psycopg import errors

from app.database.connection import get_connection
from app.repositories import team_member_repository
from app.schemas.team_member import TeamMemberCreate, TeamMemberUpdate


def get_all_team_members() -> list[dict]:
    with get_connection() as conn:
        return team_member_repository.get_all_team_members(conn)


def get_team_member_by_id(member_id: int) -> dict:
    with get_connection() as conn:
        member = team_member_repository.get_team_member_by_id(conn, member_id)
        if not member:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Team member not found",
            )
        return member


def create_team_member(payload: TeamMemberCreate) -> dict:
    try:
        with get_connection() as conn:
            created = team_member_repository.create_team_member(conn, payload.model_dump())
            conn.commit()
            return created
    except errors.UniqueViolation as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A team member with this email already exists",
        ) from exc


def update_team_member(member_id: int, payload: TeamMemberUpdate) -> dict:
    updates = payload.model_dump(exclude_unset=True)
    try:
        with get_connection() as conn:
            existing = team_member_repository.get_team_member_by_id(conn, member_id)
            if not existing:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Team member not found",
                )
            updated = team_member_repository.update_team_member(conn, member_id, updates)
            conn.commit()
            return updated
    except errors.UniqueViolation as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A team member with this email already exists",
        ) from exc


def delete_team_member(member_id: int) -> None:
    with get_connection() as conn:
        deleted = team_member_repository.delete_team_member(conn, member_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Team member not found",
            )
        conn.commit()