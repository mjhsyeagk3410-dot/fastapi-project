# model_dump 메서드
# 부분 Update 처리할 때 많이 활용 
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: int
    stock: int = 0

product = Product(name="keyboard", price=50000)

# 클래스 객체를 파이썬 딕셔너리로 변화 {"키":"값"}
data = product.model_dump(exclude_unset=True)
print(data)

# model_copy
# pydantic 객체를 복제해서 새로운 모델(클래스)로 생성
# model_dump, model_copy PATCH API 생성할 떄 많이 활용

new_data = product.model_copy(update={"price": 60000})
print(new_data) # 복제된 Pydantic 객체
print(new_data.model_dump(exclude_unset=True)) # 파이썬 딕셔너리로 변화