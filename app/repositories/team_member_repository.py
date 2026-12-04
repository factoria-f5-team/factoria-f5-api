from psycopg import Connection


def get_all_team_members(conn: Connection) -> list[dict]:
    query = """
        SELECT id, name, email, role, created_at
        FROM public.team_members
        ORDER BY id DESC
    """
    with conn.cursor() as cur:
        cur.execute(query)
        return list(cur.fetchall())


def get_team_member_by_id(conn: Connection, member_id: int) -> dict | None:
    query = """
        SELECT id, name, email, role, created_at
        FROM public.team_members
        WHERE id = %s
    """
    with conn.cursor() as cur:
        cur.execute(query, (member_id,))
        return cur.fetchone()


def create_team_member(conn: Connection, data: dict) -> dict:
    query = """
        INSERT INTO public.team_members (name, email, role)
        VALUES (%s, %s, %s)
        RETURNING id, name, email, role, created_at
    """
    params = (
        data["name"],
        data["email"],
        data["role"],
    )
    with conn.cursor() as cur:
        cur.execute(query, params)
        return cur.fetchone()


def update_team_member(conn: Connection, member_id: int, fields: dict) -> dict | None:
    if not fields:
        return get_team_member_by_id(conn, member_id)

    assignments = ", ".join(f"{col} = %s" for col in fields)
    values = list(fields.values()) + [member_id]

    query = f"""
        UPDATE public.team_members
        SET {assignments}
        WHERE id = %s
        RETURNING id, name, email, role, created_at
    """
    with conn.cursor() as cur:
        cur.execute(query, values)
        return cur.fetchone()


def delete_team_member(conn: Connection, member_id: int) -> bool:
    query = "DELETE FROM public.team_members WHERE id = %s"
    with conn.cursor() as cur:
        cur.execute(query, (member_id,))
        return cur.rowcount > 0