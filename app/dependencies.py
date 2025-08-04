from fastapi import Depends, HTTPException
from .auth import get_current_user
from .models import User

def get_current_active_user(current_user: User = Depends(get_current_user)):
    return current_user

def organizer_required(current_user: User = Depends(get_current_active_user)):
    if current_user.role.value != "organizer":
        raise HTTPException(status_code=403, detail="Only organizers allowed")
    return current_user

def customer_required(current_user: User = Depends(get_current_active_user)):
    if current_user.role != "customer":
        raise HTTPException(status_code=403, detail="Only customers allowed")
    return current_user
