"""
Pydantic(파이덴틱)
- 데이터 구조화 (클래스)
- 데이터 타입 유효성 검증
- JSON 자동 변환
"""
# HTTPException HTTP 오류 응답 발생시키는 FastAPI 클래스
from fastapi import FastAPI, HTTPException
# Pydantic의 데이터 검증 기능을 제공하는 기본 클래스
from pydantic import BaseModel, Field
# 열거형(Enumerator) Enum 파이썬 표준 라이브러리
from enum import Enum

# itemColor : ItemColor = black
# red/green/blue
class ItemColor(str, Enum):
    red = "red"
    green = "green"
    blue = "blue"

class Item(BaseModel):
    id: int
    name: str = Field(description="상품명")
    color: ItemColor | None = Field(default=None, description="상품 색상")

# 수정 요청할 때 사용할 모델
class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, description="상품명")
    color: ItemColor | None = Field(default=None, description="상품색상")

initial_items = [
    Item(id=1, name="Item A", color=ItemColor.red),
    Item(id=2, name="Item B", color=ItemColor.green),
]

# 위 initial_items를 더 쉽게 쓰기 위해 쓰는방법
# 딕셔너리 dict[키, 값]
# {키: 값 for 변수 in 리스트} 딕셔너리 컴프리핸션
# item은 i로 축약해도됨(가독성을 신경써서 item으로 한것)
prod_items : dict[int, Item] = { item.id: item for item in initial_items}