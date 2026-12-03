from uuid import UUID


def insert_request(conn, data: dict) -> dict | None:
    return conn.execute(
        """
        INSERT INTO public.requests (
            title, type, briefing, due_date, requester_name, requester_email,
            image_url, image_public_id, status, assignee_id
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id, title, type, briefing, due_date, requester_name,
                  requester_email, image_url, image_public_id, status,
                  assignee_id, created_at::date AS created_at
        """,
        (
            data["title"],
            data["type"],
            data["briefing"],
            data["due_date"],
            data["requester_name"],
            data["requester_email"],
            data["image_url"],
            data["image_public_id"],
            data["status"],
            data["assignee_id"],
        ),
    ).fetchone()


def fetch_all_requests(conn) -> list[dict]:
    return conn.execute(
        """
        SELECT id, title, type, briefing, due_date, requester_name,
               requester_email, image_url, image_public_id, status,
               assignee_id, created_at::date AS created_at
        FROM public.requests
        ORDER BY created_at DESC, id
        """
    ).fetchall()


def fetch_request_by_id(conn, request_id: UUID) -> dict | None:
    return conn.execute(
        """
        SELECT id, title, type, briefing, due_date, requester_name,
               requester_email, image_url, image_public_id, status,
               assignee_id, created_at::date AS created_at
        FROM public.requests
        WHERE id = %s
        """,
        (request_id,),
    ).fetchone()


def update_request_row(conn, request_id: UUID, fields: dict) -> dict | None:
    assignments = [f"{col} = %s" for col in fields]
    values = list(fields.values()) + [request_id]
    return conn.execute(
        f"""
        UPDATE public.requests
        SET {", ".join(assignments)}
        WHERE id = %s
        RETURNING id, title, type, briefing, due_date, requester_name,
                  requester_email, image_url, image_public_id, status,
                  assignee_id, created_at::date AS created_at
        """,
        tuple(values),
    ).fetchone()


def delete_request_row(conn, request_id: UUID) -> dict | None:
    return conn.execute(
        """
        DELETE FROM public.requests
        WHERE id = %s
        RETURNING id, image_public_id
        """,
        (request_id,),
    ).fetchone()