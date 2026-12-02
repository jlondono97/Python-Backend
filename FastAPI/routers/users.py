from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
# python -m uvicorn users:app --reload
router = APIRouter(tags=["users"],
                    responses={404: {"message": "No encontrado"}})

class User(BaseModel):
    id: int 
    nombre: str
    apellido: str
    url: str
    edad: int

users_list = [User(
                id = 1,
                nombre = "Juan Esteban", 
                apellido = "Londoño Mejía", 
                url = "www.juan.com", 
                edad = 29),
            User(
                id = 2,
                nombre = "Emily", 
                apellido = "Nutria Oficial", 
                url = "www.nutriaoficial.com", 
                edad = 15),
            User(
                id =  3,
                nombre = "Coco", 
                apellido = "Cheems", 
                url = "www.coco.com", 
                edad = 9)]

@router.get("/users")
async def users():
    return users_list

# Path
@router.get("/user/{id}")
async def user(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {'error' : 'No se encontro el usuario'}

@router.post("/user/", response_model=User, status_code=201)
async def user(user: User):
    if isinstance(buscar_usuario(user.id), User):
        raise HTTPException(status_code=404, detail="Usuario ya existe")
    
    users_list.append(user)
    return user

@router.put("/user/")
async def user(user: User):
    Encontrar = False

    for index, encontrar_usuario in enumerate(users_list):
        if encontrar_usuario.id == user.id:
            users_list[index] = user
            Encontrar == True

    if not Encontrar:
        return {"error": "No se actualizó el usuario"}
    
    return user

@router.delete("/user/{id}")
async def user(id: int):
    Encontrar = False

    for index, encontrar_usuario in enumerate(users_list):
        if encontrar_usuario.id == id:
            del users_list[index]
            Encontrar == True

    if not Encontrar:
        return {"error": "No se eliminó el usuario"}

# Query
@router.get("/userquery/")
async def user(id: int):
    return buscar_usuario(id)

def buscar_usuario(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {'error' : 'No se encontro el usuario'}

@router.get("/usersjson")
async def usersjson():
    return [{"nombre": "Juan Esteban", "apellido": "Londoño Mejía", "url": "www.juan.com", "edad": 29},
            {"nombre": "Emily", "apellido": "Nutria Oficial", "url": "www.nutriaoficial.com", "edad": 15},
            {"nombre": "Coco", "apellido": "Cheems", "url": "www.coco.com", "edad": 9}]    