# booking_routes.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..auth import get_current_user, require_role
from ..models import Booking, Customer, Event, Ticket
from ..schemas import BookingCreate
from datetime import datetime
from ..tasks import log_ticket_booking

router = APIRouter(prefix="/bookings", tags=["Bookings"])

@router.post("/", dependencies=[Depends(require_role("customer"))])
def book_ticket(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    # Get customer profile linked to this user
    customer = db.query(Customer).filter_by(user_id=user["id"]).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer profile not found")

    # Validate ticket exists and belongs to the specified event
    ticket = db.query(Ticket).filter_by(id=booking_data.ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    # Check ticket quantity
    if ticket.quantity_available < booking_data.quantity:
        raise HTTPException(status_code=400, detail="Not enough tickets available")

    # Create the booking
    booking = Booking(
        customer_id=customer.id,
        event_id=ticket.event_id,
        ticket_id=ticket.id,
        quantity=booking_data.quantity,
        booked_at=datetime.now()
    )

    # Update ticket availability
    ticket.quantity_available -= booking_data.quantity

    db.add(booking)
    db.commit()
    db.refresh(booking)

    log_ticket_booking.apply_async(args=[ticket.id, booking.quantity])

    return booking
