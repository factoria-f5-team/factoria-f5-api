from psycopg import Connection


def get_all_assets(conn: Connection) -> list[dict]:
    query = """
        SELECT id, title, category, file_url, public_id, created_at
        FROM public.assets
        ORDER BY id DESC
    """
    with conn.cursor() as cur:
        cur.execute(query)
        return list(cur.fetchall())


def get_asset_by_id(conn: Connection, asset_id: int) -> dict | None:
    query = """
        SELECT id, title, category, file_url, public_id, created_at
        FROM public.assets
        WHERE id = %s
    """
    with conn.cursor() as cur:
        cur.execute(query, (asset_id,))
        return cur.fetchone()


def create_asset(conn: Connection, data: dict) -> dict:
    query = """
        INSERT INTO public.assets (
            title, category, file_url, public_id
        )
        VALUES (%s, %s, %s, %s)
        RETURNING id, title, category, file_url, public_id, created_at
    """
    params = (
        data["title"],
        data["category"],
        data["file_url"],
        data.get("public_id"),
    )
    with conn.cursor() as cur:
        cur.execute(query, params)
        return cur.fetchone()


def update_asset(conn: Connection, asset_id: int, fields: dict) -> dict | None:
    if not fields:
        return get_asset_by_id(conn, asset_id)

    assignments = ", ".join(f"{col} = %s" for col in fields)
    values = list(fields.values()) + [asset_id]

    query = f"""
        UPDATE public.assets
        SET {assignments}
        WHERE id = %s
        RETURNING id, title, category, file_url, public_id, created_at
    """
    with conn.cursor() as cur:
        cur.execute(query, values)
        return cur.fetchone()


def delete_asset(conn: Connection, asset_id: int) -> bool:
    query = "DELETE FROM public.assets WHERE id = %s"
    with conn.cursor() as cur:
        cur.execute(query, (asset_id,))
        return cur.rowcount > 0