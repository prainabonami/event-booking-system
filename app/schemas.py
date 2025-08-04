from pydantic import BaseModel
from enum import Enum
from typing import Optional

# Enum for role (optional for better validation)
class UserRole(str, Enum):
    customer = "customer"
    organizer = "organizer"

# User creation request
class UserCreate(BaseModel):
    username: str
    password: str
    role: UserRole

# User response (sanitized)
class UserResponse(BaseModel):
    id: int
    username: str
    role: UserRole

    class Config:
        orm_mode = True

# Token response
class Token(BaseModel):
    access_token: str
    token_type: str

# Login form request (for OAuth2PasswordRequestForm, no need to redefine)

# Event creation
class EventCreate(BaseModel):
    name: str
    date: str
    venue: str

class EventUpdate(BaseModel):
    name: Optional[str] = None
    date: Optional[str] = None
    venue: Optional[str] = None

class BookingCreate(BaseModel):
    event_id: int
    ticket_type: str


# Event response
class EventResponse(BaseModel):
    id: int
    title: str
    description: str
    organizer_id: int

    class Config:
        orm_mode = True
