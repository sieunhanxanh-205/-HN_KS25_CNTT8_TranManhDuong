from sqlachemy import create_engine
from sqlachemy.ext.declarative import declarative_base
from sqlachemy.orm import sessionmaker, relationship
from sqlachemy import Boolean, Column, Integer, String, CheckConstraint, ForeignKey

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/movie_ticket_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker (autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
class Movie(Base):
    __tablename__ = "movie"
    id = Column(Integer, primary_key=True,index=True)
    namee = Column(String(100), nullable=False)
    director = Column(String(100))
    tickets = relationship("Tickets",back_populates="movie")
    
class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer,primary_key=True,index=True)
    ticket_code = Column(String(20), nullable=False)
    seat_number = Column(String(10), nullable=False)
    price = Column(float,nullable=False)
    movie_id = Column(Integer,ForeignKey("id"))
    __table_arg__ = (CheckConstraint(price>0))