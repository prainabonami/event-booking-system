from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from enum import Enum as PyEnum
from datetime import datetime

Base = declarative_base()

# User roles for shared auth table
class UserRole(PyEnum):
    organizer = "organizer"
    customer = "customer"

# Shared User model for authentication
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)

    organizer_profile = relationship("EventOrganizer", back_populates="user", uselist=False)
    customer_profile = relationship("Customer", back_populates="user", uselist=False)


# Event Organizer profile table
class EventOrganizer(Base):
    __tablename__ = "event_organizers"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    organization_name = Column(String, nullable=True)

    user = relationship("User", back_populates="organizer_profile")
    events = relationship("Event", back_populates="organizer")


# Customer profile table
class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    preferences = Column(Text, nullable=True)

    user = relationship("User", back_populates="customer_profile")
    bookings = relationship("Booking", back_populates="customer")


# Event created by organizers
class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    venue = Column(String, nullable=False)
    date = Column(DateTime, nullable=False)
    organizer_id = Column(Integer, ForeignKey("event_organizers.id"), nullable=False)

    organizer = relationship("EventOrganizer", back_populates="events")
    tickets = relationship("Ticket", back_populates="event", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="event")


# Ticket types per event
class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    ticket_type = Column(String, nullable=False)  # e.g., "General Admission", "VIP"
    price = Column(Float, nullable=False)
    quantity_available = Column(Integer, nullable=False)

    event = relationship("Event", back_populates="tickets")
    bookings = relationship("Booking", back_populates="ticket")


# Bookings made by customers
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    ticket_id = Column(Integer, ForeignKey("tickets.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    booked_at = Column(DateTime, default=datetime.now)

    customer = relationship("Customer", back_populates="bookings")
    event = relationship("Event", back_populates="bookings")
    ticket = relationship("Ticket", back_populates="bookings")
