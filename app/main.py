from fastapi import FastAPI
from app.api.v1.users import user_routes
from app.api.v1.projects import projects_routes
from app.api.v1.activity import activity_routes
from app.api.v1.animals import animal_routes
from app.api.v1.sales import sales_routes
from app.api.v1.tasks import task_routes
from app.api.v1.crops import crop_routes
from app.api.v1.equipment import equipment_routes
from app.api.v1.yields import yields_routes



from app.db.init_db import init_db
from app.core.banner import show_startup_banner


app = FastAPI(
    title="Farm Management API",
    description="API for Farm Management System",
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    show_startup_banner()
    init_db()


app.include_router(user_routes.router, prefix="/api/v1/users", tags=["users"])
app.include_router(projects_routes.router, prefix="/api/v1/projects", tags=["projects"])
app.include_router(activity_routes.router, prefix="/api/v1/activity", tags=["activity"])
app.include_router(animal_routes.router, prefix="/api/v1/animals", tags=["animals"])
app.include_router(sales_routes.router, prefix="/api/v1/sales", tags=["sales"])
app.include_router(task_routes.router, prefix="/api/v1/tasks", tags=["tasks"])
app.include_router(crop_routes.router, prefix="/api/v1/crops", tags=["crops"])
app.include_router(equipment_routes.router, prefix="/api/v1/equipment", tags=["equipment"])
app.include_router(yields_routes.router, prefix="/api/v1/yields", tags=["yields"])

@app.get("/")
def root():
    return {"message": "It works"}




