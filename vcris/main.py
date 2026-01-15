from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime, timedelta

app = FastAPI(title="Video Cassette Rental Information System")



# -------MODELS-------

class LoginRequest(BaseModel):
    email: str
    password: str

class Cassette(BaseModel):
    id: int
    title: str
    available: bool = True

class RentalRequest(BaseModel):
    cassette_id: int
    days: int

# -------MOCK DATA-------

cassettes = [
    Cassette(id=1, title="The Matrix", available=True),
    Cassette(id=2, title="Back to the Future", available=True),
]

rentals = []

# -------AUTH-------


@app.post("/login")
def login(data: LoginRequest):
    return {
        "message": "Login successful",
        "token": "mock-jwt-token"
    }

# -------CASSETTES-------

@app.get("/cassettes", response_model=List[Cassette])
def list_cassettes():
    return cassettes

# -------RENTALS-------


@app.post("/rentals")
def create_rental(request: RentalRequest):
    cassette = next((c for c in cassettes if c.id == request.cassette_id), None)

    if not cassette:
        raise HTTPException(status_code=404, detail="Cassette not found")

    if not cassette.available:
        raise HTTPException(status_code=400, detail="Cassette not available")

    cassette.available = False

    rental = {
        "cassette_id": cassette.id,
        "rented_at": datetime.now(),
        "due_date": datetime.now() + timedelta(days=request.days),
        "status": "ACTIVE"
    }

    rentals.append(rental)
    return rental

@app.post("/rentals/{cassette_id}/return")
def return_rental(cassette_id: int):
    cassette = next((c for c in cassettes if c.id == cassette_id), None)

    if not cassette:
        raise HTTPException(status_code=404, detail="Cassette not found")

    cassette.available = True

    return {
        "message": "Cassette returned successfully",
        "returned_at": datetime.now()
    }
