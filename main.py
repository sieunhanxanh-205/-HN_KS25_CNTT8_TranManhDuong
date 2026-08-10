from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlachemy.orm import Session
from database import get_db, Movie, Ticket, db

app = FastAPI()

class TicketCreate(BaseModel):
    customer_name: str
    seat_number: str
    movie_id: int
    
@app.post("/tickets", status_code=201)
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    if ticket.customer_name == "":
        return {"message": "Ten khach ko duoc de trong"}
    if ticket.seat_number == "":
        return {"message": "So ghe ko duoc de trong"}
    existing_movie = db.query(Movie).filter(Movie.id == ticket.movie_id).first()
    if not existing_movie:
        return {"message": "Phim ko ton tai"}
    new_ticket = Ticket(
        customer_name = ticket.customer_name,
        seat_number = ticket.seat_number,
        movie_id = ticket.movie_id
        
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket