from fastapi import APIRouter, HTTPException, Depends, Form, UploadFile, File, status
from app.api.deps import get_current_user
from app.models.event import RSVP
from sqlalchemy.orm import Session
from typing import List
from app.schemas.event import EventCreate, EventResponse
from app.schemas.rsvp import RSVPCreate, RSVPResponse

from app.db.session import get_db
from app.schemas.event import EventResponse
from app.schemas.rsvp import RSVPResponse
from app.services import event_service, rsvp_service
from app.core.file_handler import save_flyer
from app.services.rsvp_service import RSVPService
from app.schemas.auth import LoginRequest, Token
from app.core.security import create_access_token
from app.core.config import settings

router = APIRouter(prefix=settings.API_V1_STR, tags=["Events"])


@router.post("/signup", response_model= RSVPResponse, status_code=status.HTTP_201_CREATED)
def signup(RSVP_in: RSVPCreate, db: Session = Depends(get_db)):
    #Check existing rsvp
    existing_rsvp = RSVPService.get_RSVP_by_email(db, RSVP_in.email)
    if existing_rsvp:
        raise HTTPException(
            status_code = 400, details="Email already registerd"
        )

    # create non-exisitng rsvp
    try:
        rsvp = rsvp_service.create_rsvp(db, RSVP_in)
        db.commit()
        return rsvp
    
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500, detail="Internal Server Error"
        ) from e


@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    rsvp = RSVPService.get_RSVP_by_email(db, login_data.email)
    if not rsvp (login_data.email):
        raise HTTPException(
            status_code=400, details ="invalid email"
        )
    access_token = create_access_token(email=rsvp.email)
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/", response_model=EventResponse)
def create_event(
    title: str = Form(...),
    description: str = Form(...),
    date: str = Form(...),
    location: str = Form(...),
    flyer: UploadFile | None = File(None),
    db: Session = Depends(get_db),
):
    flyer_path = save_flyer(flyer) if flyer else None
    return event_service.create_event(
        db,
        event_data=EventCreate(
            title=title,
            description=description,
            date=date,
            location=location,
        ),
        flyer_path=flyer_path,
    )


@router.get("/", response_model=List[EventResponse])
def list_events(db: Session = Depends(get_db)):
    return event_service.get_events(db)


@router.post("/{event_id}/rsvp", response_model=RSVPResponse)
def rsvp_event(
    event_id: int,
    name: str = Form(...),
    email: str = Form(...),
    db: Session = Depends(get_db),
):
    return rsvp_service.create_rsvp(
        db,
        event_id,
        RSVPCreate(name=name, email=email),
    )

@router.get("/{event_id}/rsvps", response_model=List[RSVPResponse])
def list_rsvps(event_id: int, db: Session = Depends(get_db)):
    return rsvp_service.get_event_rsvps(db, event_id)
