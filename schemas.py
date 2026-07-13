from pydantic import BaseModel,Field

class meeting_room_requestDTO(BaseModel):
    room_name : str
    floor : str
    capacity : int
    status : str

