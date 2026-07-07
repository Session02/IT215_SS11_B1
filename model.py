from database import Base
from sqlalchemy import Column, Integer, String
from pydantic import BaseModel

class ParkingSLotModel(Base):
    __tablename__ = "parking_lot"
    id = Column (Integer, primary_key=True, autoincrement=True)
    slot_code = Column(String(50), nullable=False, unique=True)
    zone_name = Column(String(255), nullable=False)
    max_weight = Column(Integer, nullable=False)
    is_available = Column(Integer, default=1)

class ParkingSchema(BaseModel):
    slot_code: str
    zone_name: str
    max_weight: int
    is_available: int