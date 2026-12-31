# 05 backend day1 project / fastapi-project

```sh
# 서버 실행 명령어
uv run fastapi dev

# 테스트 방법
curl http://localhost:8000/
curl http://localhost:8000/ -i
```

# 261230(수)

## 1교시

- fastapi를 위한 개발 환경 세팅 및 가상환경 세팅 및 fastapi[standard] 설치
- main.py 수정 및 입력 / uv run fastapi dev로 서버 실행해보기

## 2교시

- 서버의 docs 들어가보기
- 테스트방법1: 터미널에서 curl http://localhost:8000/ 를 사용해서 {"message":"Hello World"}(fastapi-project) 확인
- 테스트방법2: 터미널에서 curl http://localhost:8000/ -i 를 사용해서
  date: Wed, 30 Dec 2026 01:17:03 GMT
  server: uvicorn
  content-length: 25
  content-type: application/json

{"message":"Hello World"} 확인

- 터미널: curl http://localhost:8000/ping 하면
  {"status":"pong"}이 나옴
- 터미널: curl http://localhost:8000/items/123 하면
  {"item_id":123}이 나옴
- 터미널: curl http://localhost:8000/items/abc 하면
  {"detail":[{"type":"int_parsing","loc":["path","item_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}이 나옴
- 터미널 curl http://localhost:8000/items/abc -i 하면
  HTTP/1.1 422 Unprocessable Content
  date: Wed, 30 Dec 2026 01:30:31 GMT
  server: uvicorn
  content-length: 152
  content-type: application/json

{"detail":[{"type":"int_parsing","loc":["path","item_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]} 이 나옴

- 루트에 routers 폴더 만들기
- routers/(언더바2개)init(언더바2개).py 파일을 만들기. 언더바를 '별'로 인식해서 텍스트 그대로 씀.
- main.py에 있던 item_id 블럭을 routers/items.py로 잘라내서 가져오기. 여기서 router = APIRouter(prefix="/items") 선언을 해서 @app.get이 아닌 @app.router로 변경해야함

## 3교시 (오전수업끝)

- items.py 수정
- 터미널: curl http://localhost:8000/items/123\?\=keyboard 하면
  {"item_id":123,"q":null}이 나옴
- 미니 미션: 0점
- models 폴더 만들고 그 안에 item.py 파일 만들기 또 여기에도 **init**.py 추가하기
- item.py 수정하기

## 4교시 (오후수업 시작)

- item.py, item.py 수정
- HTTPException 불러오기, ItemColor 불러오기
- http://localhost:8000/redoc 으로 들어가서 확인하는 방법

## 추가 복습 특강

- 주석 몇개 수정
- **init**.py를 안쓰면 에러가 뜨게됨 왜? 패키지를 찾아갈때 경로를 찾아가게 만들어주는것. (별표는 언더바임)

# 261231 (목)

## 1교시

- post 쓰는 법 실습하기(items.py)
- status_code=201
- subscription문법
- post는 파라미터 전달을 하지 않는다
- post를 하고 get을 하는 플로우 진행해봄

## 2교시

### items.py

- 20번 read_items() 괄호안에 color: ItemColor | None=None 추가
- 23-25번줄 if문 추가
- 28번줄 리턴안에 if item.color == color 추가
- 나머지 깃허브 커밋 내역 참고

### 업데이트 배우기(demo.py)

- 루트에 demo.py 만들기
- exclude_unset=True 세팅되지 않은것은 true하겠다.
- model_dump()
- model_copy()

### 패치 배우기

item.py

- 새 클래스 추가(ItemUpdate) 26-29줄

items.py

- 2번에 ItemUpdat 추가
- 43~48번에 patch하기 위한 코드 추가

## 3교시 (오전수업끝)

### 패치 배우기

items.py

- 48번 패스 지우고, if문 추가(49번줄까지)
- 51-58번 추가

### 삭제 배우기

items.py

- 60~69번 추가

### supabase에 연결하기

- uv add "psycopg[binary]" python-dotenv
- supabase에서 새 프로젝트 만들고 비밀번호랑 연결해주는 코드 복사해서 .env에 DATABASE_URL=로 추가
- .gitignore에 .env 포함시키기

## 4교시 (오후수업시작)

### supabase 활용

- supabase에 질문잡담방 쿼리문 복사해서 sql에 넣고 실행하기
- 다음주에 돌아올 커밋 하나 해놓기
- 프로젝트 폴더 루트에 db 폴더 만들기

### db폴더

- **init**.py랑 database.py만들기
- test_db.py만들기

### database.py

- 파일 작성

### test_db.py

- 파일작성
- 실행할때는 uv run python -m db.test_db

## 추가 복습 특강
