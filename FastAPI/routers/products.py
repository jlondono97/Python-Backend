from fastapi import APIRouter

router = APIRouter(prefix="/products",
                    tags=["products"],
                    responses={404: {"message": "No encontrado"}})

products_list = ["p 1", "p 2", "p 3"]

@router.get("/")
async def users():
    return products_list

@router.get("/{id}")
async def users(id: int):
    return products_list[id]