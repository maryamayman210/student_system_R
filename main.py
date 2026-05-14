from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.core.config import settings
from app.core.database import engine, Base, create_tables
from app.models import User, Student, AuditLog
from app.api.v1 import router as api_router
from app.middleware.logging_middleware import LoggingMiddleware
from loguru import logger

# ✅ إنشاء الجداول عند بدء التشغيل
create_tables()

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

# Add logging middleware
app.add_middleware(LoggingMiddleware)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (Frontend)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Root endpoint - serve frontend
@app.get("/")
async def root():
    return FileResponse("app/static/index.html")

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Include API router
app.include_router(api_router, prefix="/api/v1")

logger.info(f"🚀 {settings.APP_NAME} started successfully")