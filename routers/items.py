from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, prod_items

router = APIRouter(prefix="/items", tags=["상품"])

# =============================================================
# 경로 데코레이터
# http://127.0.0.1:8000/items/123
# 쿼리 매개변수 q : query
# http://127.0.0.1:8000/items/123?q=abc&price=20000
# -> 이 화살표 표시는 리턴을 표시함
# =============================================================
@router.get("/{item_id}", summary="개별 상품 조회")
def read_item(item_id : int) -> Item:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다.")
    
    return prod_items[item_id]

# 퀴즈1 상품Id, 가격, 수량을 입력받아서 합계금액을 반환 라우터
# http://localhost:8000/items/order/1234?price=1000&qty=5
# 멈춘 이유: 뭐 어디서부터 시작을 해야하는지 잘모르겠음. 
# 일단 생각이 드는건 위에 item_id는 id고, q는 상품이름, price가 가격이면, 
# 합계금액을 만들려면 연산함수를 써서 조건식을 만들어서 합계를 받는방식인건가? 
# 일단 위 qty는 담은 수량을 의미하는것같고. 답은 애초에 새로운 라우터 블럭을 만들어야했고, 
# /order/를 추가해야했고 이후에는 이제 다시 타입 명시를 하고 리턴에서 합계금액을 만들기 위한 
# 연산자를 써서 만드는거였음
@router.get("/order/{item_id}")
def sum_price(item_id: int, price: int = 1000, qty: int = 1):
    return{"sum_price": price * qty}