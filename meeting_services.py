from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import meetingModel
from schemas import meeting_room_requestDTO

def get_meeting_rooms(db: Session):
    meeting_room = db.query(meetingModel).all()
    if not meeting_room:
        raise HTTPException(status_code=404,detail="không tìm thấy phòng")
    return{
        "statusCode": 200,
        "error": "null",
        "message": "Lấy danh sách phòng họp thành công",
        "data": meeting_room
    }

def create_meeting_room(db: Session, room: meeting_room_requestDTO):
    new_meeting_room = meetingModel(
        room_name = room.room_name,
        floor = room.floor,
        capacity = room.capacity,
        status = room.status
    )
    db.add(new_meeting_room)
    db.commit()
    db.refresh(new_meeting_room)
    return {
        "statusCode": 201,
        "error": "null",
        "message": "Thêm phòng họp thành công",
        "data": new_meeting_room
    }

def get_detail_by_id(db:Session,room_id: int):
    meeting_room = db.query(meetingModel).filter(meetingModel.id == room_id).first()
    if meeting_room is None:
        raise HTTPException(status_code=404, detail="Room not found")

    return {
        "statusCode": 200,
        "error": "null",
        "message": "Thêm phòng họp thành công",
        "data": meeting_room
    }

# lấy room qua status, nhận từ khoá status qua query parameter
def get_detail_by_status(db: Session,status:str):
    meeting_room = db.query(meetingModel).filter(meetingModel.status == status).all()
    if not meeting_room:
        raise HTTPException(status_code=404, detail="No rooms found for this status")
    return {
        "statusCode": 201,
        "error": "null",
        "message": "Thêm phòng họp thành công",
        "data": meeting_room
    }

def delete_by_id(db:Session,room_id:int):
    meeting_room = db.query(meetingModel).filter(meetingModel.id == room_id).first()
    if meeting_room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    db.delete(meeting_room)
    db.commit()
    return {
        "statusCode": 200,
        "error": "null",
        "message": "Room deleted successfully",
        "data": meeting_room
    }
