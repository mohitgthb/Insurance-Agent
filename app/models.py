from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text
)

from sqlalchemy.orm import relationship

from app.database import Base

def utc_now():
    return datetime.now(timezone.utc)

class Lead(Base):

    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String(20), nullable=False, unique=True, index=True)

    insurance_type = Column(String(50))

    timeline = Column(String(100))

    status = Column(
        String(30),
        default="new"
    )

    opted_out = Column(
        Boolean,
        default=False,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        default=utc_now
    )

    messages = relationship(
        "Message",
        back_populates="lead"
    )

    followups = relationship(
        "FollowUp",
        back_populates="lead"
    )


class Message(Base):

    __tablename__ = "messages"

    id = Column(
        Integer,
        primary_key=True
    )

    lead_id = Column(
        Integer,
        ForeignKey("leads.id"),
        nullable=False
    )

    message_sid = Column(
        String(150),
        unique=True,
        nullable=False
    )

    direction = Column(
        String(20),
        nullable=False
    )

    body = Column(
        Text,
        nullable=False
    )

    status = Column(
        String(30),
        default="received"
    )

    created_at = Column(
        DateTime(timezone=True),
        default=utc_now
    )

    lead = relationship(
        "Lead",
        back_populates="messages"
    )


class FollowUp(Base):

    __tablename__ = "followups"

    id = Column(
        Integer,
        primary_key=True
    )

    lead_id = Column(
        Integer,
        ForeignKey("leads.id"),
        nullable=False
    )

    message = Column(
        Text,
        nullable=False
    )

    scheduled_at = Column(
        DateTime(timezone=True),
        nullable=False
    )

    status = Column(
        String(30),
        default="pending"
    )

    attempts = Column(
        Integer,
        default=0
    )

    lead = relationship(
        "Lead",
        back_populates="followups"
    )