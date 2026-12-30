from fastapi import APIRouter

router = APIRouter(prefix="/items", tags=["상품"])

# =============================================================
# 경로 데코레이터
# http://127.0.0.1:8000/items/123
# =============================================================
@router.get("/{item_id}")
def read_item(item_id : int):
    return {"item_id" : item_id}