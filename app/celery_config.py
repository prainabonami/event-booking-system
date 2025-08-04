from celery import Celery

# Create a Celery instance with Redis as the broker
celery_app = Celery(
    "ticket_booking",
    broker="redis://localhost:6379/0",  # Make sure Redis is running
    backend="redis://localhost:6379/0", # For result backend (optional)
)

# Configure Celery settings if needed (optional)
celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
)
