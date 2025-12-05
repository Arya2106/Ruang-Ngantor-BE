from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from app.database import engine,SessionLocal,get_db
from sqlalchemy.ext.declarative import declarative_base
from app.models import user, rooms, room_membership
from app.models.user import User
from app.models.room_membership import Room_Membership
from app.database import Base
from app.routers import user,room,room_membership,auth,attendance,task_assignments,tasks,messages,ws_chat,attendance_request
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:5173",   # React (Vite)
    "http://127.0.0.1:5173",
]

# Tambahkan middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    
    allow_credentials=True,
    allow_methods=["*"],          # semua metode (GET, POST, dll)
    allow_headers=["*"],          # semua header
)

@app.get("/")
def root():
    return {"message": "Hello World"}
    
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(room.router)
app.include_router(room_membership.router)
app.include_router(attendance.router)
app.include_router(attendance_request.router)
app.include_router(tasks.router)
app.include_router(task_assignments.router)
app.include_router(messages.router)
app.include_router(ws_chat.router)