import uvicorn
from fastapi import FastAPI
from fastapi_w_jwt_auth import app as basic_router

app = FastAPI()

# attach routes from basic.py
app.include_router(basic_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
