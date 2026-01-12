from fastapi import FastAPI

from app.api.v1.events import router as events_router

app = FastAPI(
    title="Event RSVP API",
    description="Backend API for creating events and managing RSVPs",
    version="1.0.0",
)


# Include routers
app.include_router(events_router)


# Health check endpoint
@app.get("/")
def root():
    return {"message": "Welco,e to RSVP API"}
