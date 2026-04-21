from fastapi import FastAPI
from schemas import BowlingFormInput
from services import generate_bowling_form

app = FastAPI(title="Khel AI Bowling Form API V2")


@app.get("/")
def home():
    return {"message": "Bowling Form API is running"}


@app.post("/bowler/form")
def bowling_form(payload: BowlingFormInput):
    return generate_bowling_form(payload)