# 운영체제 환경변수와 경로
import os

# PostgreSQL 접속하는 기능
import psycopg

# .env파일의 값을 로딩하는 함수
from dotenv import load_dotenv

# 조회결과를 딕셔너리 형태로 반환
from psycopg.rows import dict_row

# .env 파일 로딩
load_dotenv()

# 환경변수에서 데이터베이스 접속 주소를 로딩
DATABASE_URL = os.environ["DATABASE_URL"]

# ===========================================================
# PostgreSQL 접속
# ===========================================================
def get_connection():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row,
        connect_timeout=5,
        )