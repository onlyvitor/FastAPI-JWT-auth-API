from fastapi import FastAPI

app = FastAPI()

from routes.auth_route import auth_router
app.include_router(auth_router)

@app.get("/")
async def home():
    return {"message": "Welcome to the authentication API"}