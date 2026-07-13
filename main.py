from fastapi import FastAPI,Depends,status
from database import engine,Base,get_db
from sqlalchemy.orm import Session
from meeting_services import get_meeting_rooms,create_meeting_room,get_detail_by_id,get_detail_by_status,delete_by_id
from schemas import meeting_room_requestDTO
app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def test_Server():
    return{
        "message": "API đang chạy",
        "data": "null"
    }

@app.get("/meeting-rooms",status_code=status.HTTP_200_OK)
def show_meeting_rooms(db: Session= Depends(get_db)):
    meeting_rooms = get_meeting_rooms(db)
    return meeting_rooms

@app.post("/meeting-rooms",status_code=status.HTTP_201_CREATED)
def add_meeting_room(room: meeting_room_requestDTO, db: Session = Depends(get_db)):
    meeting_room = create_meeting_room(db,room)
    return meeting_room

@app.get("/meeting-rooms/search")
def find_meeting_room_by_status(room_status: str, db: Session = Depends(get_db)):
    meeting_room = get_detail_by_status(db, room_status)
    return meeting_room

@app.get("/meeting-room/{room_id}")
def find_meeting_room_by_id(room_id: int, db: Session = Depends(get_db)):
    meeting_room = get_detail_by_id(db,room_id)
    return meeting_room

@app.delete("/meeting-room/{room_id}")
def delete_room(room_id : int,db: Session = Depends(get_db)):
    meeting_room = delete_by_id(db,room_id)
    return meeting_room
