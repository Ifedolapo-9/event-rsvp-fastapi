from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.event import Event, RSVP
from app.schemas.rsvp import RSVPCreate


class RSVPService:

    @staticmethod 
    def get_RSVP_by_email(db_session: Session, email: str):
        return db_session.query(RSVP).filter(RSVP.email == email).first()


def create_rsvp(db: Session, event_id: int, rsvp_data: RSVPCreate):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    rsvp = RSVP(
        event_id=event_id,
        name=rsvp_data.name,
        email=rsvp_data.email,
    )
    db.add(rsvp)
    db.flush()
    db.refresh(rsvp)
    return rsvp

def create_signup_rsvp(db: Session, rsvp_data: RSVPCreate):
    rsvp = RSVP(name=rsvp_data.name, email=rsvp_data.email)
    db.add(rsvp)
    db.commit()
    db.refresh(rsvp)
    return rsvp


def get_event_rsvps(db: Session, event_id: int):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return event.rsvps
