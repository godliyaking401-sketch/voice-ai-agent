from services.language import detect_language
from fastapi import FastAPI

app = FastAPI()

appointments = []

@app.get("/")
def home():
    return {
        "message": "Voice AI Agent Running"
    }

@app.post("/book")
def book_appointment(name: str, doctor: str, slot: str):

    appointments.append({
        "name": name,
        "doctor": doctor,
        "slot": slot
    })

    return {
        "status": "success",
        "message": f"Appointment booked with {doctor} at {slot}"
    }
@app.post("/cancel")
def cancel_appointment(name: str):

    return {
        "status": "success",
        "message": f"Appointment cancelled for {name}"
    }
@app.post("/reschedule")
def reschedule_appointment(name: str, new_slot: str):

    return {
        "status": "success",
        "message": f"Appointment rescheduled for {name} to {new_slot}"
    }
@app.get("/language")
def language(text: str):

    detected = detect_language(text)

    return {
        "text": text,
        "language": detected
    }