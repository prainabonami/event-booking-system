from fastapi import APIRouter, Depends, HTTPException, status
from .. import models
from sqlalchemy.orm import Session
from ..dependencies import organizer_required
from ..schemas import EventCreate, EventUpdate
from ..auth import require_role, get_current_user
from ..database import get_db

router = APIRouter()

@router.post("/events")
def create_event(event: EventCreate, db: Session = Depends(get_db), user = Depends(organizer_required)):
    organizer = db.query(models.EventOrganizer).filter_by(user_id=user.id).first()
    if not organizer:
        raise HTTPException(status_code=404, detail="Organizer profile not found")
    

    event = models.Event(**event.model_dump(), organizer_id=organizer.id)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event

@router.put("/{event_id}", dependencies=[Depends(require_role("organizer"))])
def update_event(
    event_id: int,
    updates: EventUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    organizer = db.query(models.EventOrganizer).filter_by(user_id=user["id"]).first()
    if not organizer:
        raise HTTPException(status_code=404, detail="Organizer profile not found")

    event = db.query(models.Event).filter_by(id=event_id, organizer_id=organizer.id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found or unauthorized")

    for key, value in updates.model_dump(exclude_unset=True).items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)
    return event

@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_role("organizer"))])
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    organizer = db.query(models.EventOrganizer).filter_by(user_id=user["id"]).first()
    if not organizer:
        raise HTTPException(status_code=404, detail="Organizer profile not found")

    event = db.query(models.Event).filter_by(id=event_id, organizer_id=organizer.id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found or unauthorized")

    db.delete(event)
    db.commit()
    return None