from fastapi import FastAPI
from routers import products, users
# python -m uvicorn main:app --reload
app = FastAPI()

# Router
app.include_router(products.router)
app.include_router(users.router)

@app.get("/")
async def root():
    return "¡Hola FastAPI!"

@app.get("/url")
async def url():
    return {"Coco" : "Cheems Oficial"}



