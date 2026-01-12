from app.db.session import SessionLocal
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.models.event import RSVP

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
):
        data = decode_access_token(token)
        if data is None:
             raise HTTPException(status_code=401, detail="invalid authentication credentials")
        event = db.query(RSVP).filter(RSVP.email == data.get("sub")).first() 
        if RSVP is None:
             raise HTTPException(status_code=401, detail="RSVP not found")
        return RSVP

