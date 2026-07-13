from database import Base
from sqlalchemy import Integer,String,Column
class meetingModel(Base):
    __tablename__ = "meeting_rooms"

    id = Column(Integer,primary_key=True,autoincrement=True)
    room_name = Column(String(255),nullable=False)
    floor = Column(String(255),nullable=False)
    capacity = Column(Integer,nullable=False)
    status = Column(String(100),nullable=False)
    