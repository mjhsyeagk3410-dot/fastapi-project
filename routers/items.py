from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, ItemUpdate, prod_items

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
def read_items(color: ItemColor | None=None) -> list[Item]:
    items = list(prod_items.values())

    # 색상 파라메터가 없을 때는 전체 상품 리턴
    if color is None:
        return items
    
    # 색상 파라메터가 지정됐을때
    return [item for item in items if item.color == color]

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

# =============================================================
# 상품 수정 PATCH
# =============================================================
@router.patch("/{item_id}", summary="상품 수정")
def update_item(item_id:int, item: ItemUpdate) -> Item:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다.")

    # 1. 수정할 필드만 추출
    update_data = item.model_dump(exclude_unset=True)
    # 2. 기존 상품을 복제(변경할 필드만 덮어쓰기)
    item_data = prod_items[item_id].model_copy(update=update_data)
    # 3. 저장
    prod_items[item_id] = item_data
    # 4. 수정한 데이터 반환
    return item_data

# =============================================================
# 상품 삭제 DELETE
# 204 - 성공 + 응답 본문이 없다.
# =============================================================
@router.delete("/{item_id}", summary="상품 삭제", status_code=204)
def delete_item(item_id: int) -> None:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다.")

    del prod_items[item_id]