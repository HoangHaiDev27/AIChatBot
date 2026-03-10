from fastapi import FastAPI
from app.api import endpoints
from app.core.database import init_db

app = FastAPI()

@app.on_event("startup")
def startup_event():
    # Khởi tạo database khi ứng dụng khởi động
    init_db()
app.include_router(endpoints.router)