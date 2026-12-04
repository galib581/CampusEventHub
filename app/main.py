from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import DatabaseManager
from app.auth_module import register_user, login_user
from app.event_module import create_event, list_events, update_event, delete_event
from app.notification_strategy import EmailNotification, SMSNotification
from app.registration_facade import EventRegistrationFacade
from app.analytics_module import get_event_analytics, get_all_analytics

app = FastAPI(
    title="CampusEventHub API",
    description="Campus Event & Registration Management System (CSE 3206 - RUET)",
    version="1.0.0",
)


class UserRegisterSchema(BaseModel):
    name: str
    email: str
    password: str
    role: str = "Student"


class UserLoginSchema(BaseModel):
    email: str
    password: str


class EventSchema(BaseModel):
    title: str
    venue: str
    event_date: str
    capacity: int


class RegistrationSchema(BaseModel):
    user_id: int
    event_id: int
    recipient: str
    channel: str = "email"


@app.post("/auth/register", tags=["1. Authentication & Roles"])
def api_register_user(payload: UserRegisterSchema):
    try:
        return register_user(DatabaseManager(), payload.name, payload.email, payload.password, payload.role)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/auth/login", tags=["1. Authentication & Roles"])
def api_login_user(payload: UserLoginSchema):
    try:
        return login_user(DatabaseManager(), payload.email, payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc))


@app.post("/events", tags=["2. Event Management"])
def api_create_event(payload: EventSchema):
    try:
        return create_event(DatabaseManager(), payload.title, payload.venue, payload.event_date, payload.capacity)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/events", tags=["2. Event Management"])
def api_list_events():
    return list_events(DatabaseManager())


@app.put("/events/{event_id}", tags=["2. Event Management"])
def api_update_event(event_id: int, payload: EventSchema):
    try:
        return update_event(DatabaseManager(), event_id, payload.title, payload.venue, payload.event_date, payload.capacity)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.delete("/events/{event_id}", tags=["2. Event Management"])
def api_delete_event(event_id: int):
    try:
        delete_event(DatabaseManager(), event_id)
        return {"deleted": True, "event_id": event_id}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/registrations", tags=["3. Registration & Notifications"])
def api_register_student(payload: RegistrationSchema):
    notifier = SMSNotification() if payload.channel.lower() == "sms" else EmailNotification()
    facade = EventRegistrationFacade(DatabaseManager(), notifier)
    try:
        return facade.register_student(payload.user_id, payload.event_id, payload.recipient)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/registrations/{registration_id}/cancel", tags=["3. Registration & Notifications"])
def api_cancel_registration(registration_id: int, recipient: str):
    facade = EventRegistrationFacade(DatabaseManager(), EmailNotification())
    try:
        return facade.cancel_registration(registration_id, recipient)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.get("/analytics", tags=["4. Analytics & Reporting"])
def api_all_analytics():
    return get_all_analytics(DatabaseManager())


@app.get("/analytics/{event_id}", tags=["4. Analytics & Reporting"])
def api_event_analytics(event_id: int):
    try:
        return get_event_analytics(DatabaseManager(), event_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))