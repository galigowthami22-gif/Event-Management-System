from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from database import Base, engine
from routers import auth_router
from routers import event_router
from routers import category_router
from routers import registration_router
from routers import ticket_router
from routers import attendance_router
from routers import dashboard_router
from routers import report_router
from routers import audit_log_router
from routers import role_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Event Management System API",
    description="Production Ready Event Management Backend",
    version="1.0.0")

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"success": False, "message": str(exc)})

app.include_router(auth_router.router)
app.include_router(event_router.router)
app.include_router(category_router.router)
app.include_router(registration_router.router)
app.include_router(ticket_router.router)
app.include_router(attendance_router.router)
app.include_router(dashboard_router.router)
app.include_router(report_router.router)
app.include_router(audit_log_router.router)
app.include_router(role_router.router)

@app.get("/", tags=["Home"])
def home():
    return {"success": True, "Program": "Event Management System API Running"}

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}