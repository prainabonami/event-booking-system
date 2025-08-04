from .celery_config import celery_app

@celery_app.task
def log_ticket_booking(ticket_id: int, quantity: int):
    # This is the async task that gets executed when a ticket is booked
    print(f"Ticket {ticket_id} has been booked. Quantity: {quantity}")
