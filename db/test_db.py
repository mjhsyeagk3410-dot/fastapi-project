from db.database import get_connection

# 테스트 실행 명령어 uv run python -m db.test_db
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM public.items ORDER BY id")
        items = cur.fetchall()
        print(items)