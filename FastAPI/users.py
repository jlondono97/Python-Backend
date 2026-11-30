from fastapi import FastAPI
from pydantic import BaseModel
# python -m uvicorn users:app --reload
app = FastAPI()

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

@app.get("/users")
async def users():
    return users_list

# Path
@app.get("/user/{id}")
async def user(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {'error' : 'No se encontro el usuario'}

@app.post("/user/")
async def user(user: User):
    if isinstance(buscar_usuario(user.id), User):
        return {"error": "Elusuario ya existe"}
    
    users_list.append(user)
    return user

@app.put("/user/")
async def user(user: User):
    Encontrar = False

    for index, encontrar_usuario in enumerate(users_list):
        if encontrar_usuario.id == user.id:
            users_list[index] = user
            Encontrar == True

    if not Encontrar:
        return {"error": "No se actualizó el usuario"}
    
    return user

@app.delete("/user/{id}")
async def user(id: int):
    Encontrar = False

    for index, encontrar_usuario in enumerate(users_list):
        if encontrar_usuario.id == id:
            del users_list[index]
            Encontrar == True

    if not Encontrar:
        return {"error": "No se eliminó el usuario"}

# Query
@app.get("/userquery/")
async def user(id: int):
    return buscar_usuario(id)

def buscar_usuario(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {'error' : 'No se encontro el usuario'}

@app.get("/usersjson")
async def usersjson():
    return [{"nombre": "Juan Esteban", "apellido": "Londoño Mejía", "url": "www.juan.com", "edad": 29},
            {"nombre": "Emily", "apellido": "Nutria Oficial", "url": "www.nutriaoficial.com", "edad": 15},
            {"nombre": "Coco", "apellido": "Cheems", "url": "www.coco.com", "edad": 9}]    