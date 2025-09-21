# backend/main.py

from fastapi import FastAPI
from routes.auth import router as auth_router
from routes.students import router as students_router
from routes.analytics import router as analytics_router
from routes.chat import router as chat_router
from fastapi.middleware.cors import CORSMiddleware
from config import settings

app = FastAPI(title="Campus Admin Agent API")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(auth_router)
app.include_router(students_router)
app.include_router(analytics_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {"message": "Campus Admin Agent API is running"}
