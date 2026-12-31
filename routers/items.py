from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, prod_items

router = APIRouter(prefix="/items", tags=["상품"])

# =============================================================
# 상품 개별 조회 (GET)
# =============================================================
@router.get("/{item_id}", summary="개별 상품 조회")
def read_item(item_id : int) -> Item:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다.")
    
    return prod_items[item_id]

# =============================================================
# 상품 목록 조회 (GET)
# =============================================================
@router.get("", summary="상품 목록 조회")
def read_items() -> list[Item]:
    items = list(prod_items.values())
    # TODO: DB Query 조회
    return [item for item in items]
# 리턴값시뮬레이션 items에서 item을 가져오는 배열 [Item A, Item B, Item C, ...]

# =============================================================
# 상품 등록 (POST)
# =============================================================
# prefix="/items"
@router.post("", summary="상품 등록", status_code=201)
def create_item(item: Item) -> Item:
    if item.id in prod_items:
        raise HTTPException(status_code=400, detail="이미 등록된 상품입니다.")

    # 딕셔너리[키] = 값 (수정, 추가) - subscription문법
    prod_items[item.id] = item
    return item