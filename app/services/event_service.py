from sqlalchemy.orm import Session
from app.models.event import Event
from app.schemas.event import EventCreate


def create_event(db: Session, event_data: EventCreate, flyer_path: str | None):
    event = Event(
        title=event_data.title,
        description=event_data.description,
        date=event_data.date,
        location=event_data.location,
        flyer_path=flyer_path,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


def get_events(db: Session):
    return db.query(Event).all()

