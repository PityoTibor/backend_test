from fastapi import FastAPI
from app.api.routers import user_router, auth_router, project_router, team_router
from app.core.error_handler import register_exception_handlers

app = FastAPI(title="Backend Test API")
register_exception_handlers(app)

app.include_router(user_router.router)
app.include_router(auth_router.router)
app.include_router(project_router.router)
app.include_router(team_router.router)

@app.get("/")
def root():
    return {"message": "Backend API is running"}




