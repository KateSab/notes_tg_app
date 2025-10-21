from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from dotenv import load_dotenv
from supabase import create_client, Client
from datetime import datetime
from fastapi import HTTPException

import os
import requests

load_dotenv()

app = FastAPI()

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Инициализация Supabase
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

if not supabase_url or not supabase_key:
    raise ValueError("Supabase URL and KEY must be set in .env")

supabase: Client = create_client(supabase_url, supabase_key)

class NoteCreate(BaseModel):
    title: str
    content: str

class NoteResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

@app.get("/api/notes/{username}")
async def get_all_notes(username: str):
    """Получить заметки пользователя по Telegram username"""
    try:
        response = supabase.from_("notes").select("*").eq("telegram_username", username).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/notes")
async def create_note(note: NoteCreate):
    """Создание заметки из Telegram"""
    try:
        # Временный owner_id (потом добавим аутентификацию)
        test_owner_id = "00000000-0000-0000-0000-000000000000"
        
        response = supabase.from_("notes").insert({
            "title": note.title,
            "content": note.content,
            "owner_id": test_owner_id
        }).execute()
        
        return response.data[0] if response.data else None
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))