# fastapi 패키지에서 FastAPI 클래스를 가져온다
from fastapi import FastAPI

app = FastAPI()

# GET, POST, PUT, PATCH, DELETE
# @는 데코레이터 문법
# get을 하면 URL 경로 /가 서버의 루트 경로라는것
@app.get("/")
def root():
    return {"message": "Hello World"}