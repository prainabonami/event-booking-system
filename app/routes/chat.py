from fastapi import APIRouter, Depends, HTTPException

router = APIRouter()

@router.post("/chat-with-bot")
def chat():
    pass