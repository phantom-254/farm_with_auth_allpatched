from fastapi import FastAPI
from app.api.v1.users import user_routes
from app.db.init_db import init_db
from app.core.banner import show_startup_banner
app = FastAPI(title="Farm Management API", description="API for Farm Management System")

@app.on_event("startup")
def on_startup():
    show_startup_banner()
    init_db()
    
app.include_router(user_routes.router, prefix="/api/v1/users", tags=["users"])





