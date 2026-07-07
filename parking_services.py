from model import ParkingSchema, ParkingSLotModel
from sqlalchemy.orm import Session
from sqlalchemy import func

from fastapi import HTTPException, status, Request
from pydantic import BaseModel
from datetime import datetime, timezone
from typing import Optional, Any


class APIResponse (BaseModel):
    statusCode: int
    message: str
    data: Optional[Any] 
    error: Optional[str]
    timestamp: str
    path: str

def success_response(statusCode: int, message: str, data: Any, request: Request):
    return APIResponse (
        statusCode= statusCode,
        message= message,
        data= data,
        error= None,
        timestamp= datetime.now(timezone.utc).isoformat(),
        path= request.url.path
    )

def fail_response(statusCode: int, message: str, error: str, request: Request):
    raise HTTPException (
        status_code= statusCode,
        detail= {
            "status_code": statusCode,
            "message": message,
            "data": None,
            "error": error,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "path": request.url.path
        }
    )


def add_parking(db: Session, parking: ParkingSchema, request: Request):
    existing_slot_code = db.query(ParkingSLotModel).filter(ParkingSLotModel.slot_code == parking.slot_code.upper()).first()
    if existing_slot_code:
        fail_response (status.HTTP_400_BAD_REQUEST, "CODE đã tồn tại!", "BAD REQUEST", request)
    try:
        new_parking_slot = ParkingSLotModel (
            slot_code = parking.slot_code.upper(),
            zone_name = parking.zone_name,
            max_weight = parking.max_weight,
            is_available = parking.is_available,
        )
        db.add(new_parking_slot)
        db.commit()
        db.refresh(new_parking_slot)

        result_data = new_parking_slot.__dict__.copy()
        result_data.pop('_sa_instance_state', None)
        return success_response (status.HTTP_201_CREATED, "Thêm thành công!", result_data, request)
    except Exception as e:
        db.rollback()
        fail_response (status.HTTP_400_BAD_REQUEST, "Thêm không thành công!", "BAD REQUEST", request)


def get_all_parking(db: Session):
    return db.query(ParkingSLotModel).all()



def get_parking_by_id(db: Session, request: Request, slot_find: str):
    curr_parking = db.query(ParkingSLotModel).filter(func.upper(ParkingSLotModel.slot_code) == slot_find.upper()).first()
    if not curr_parking:
        fail_response (status.HTTP_404_NOT_FOUND, "Parking slot not found", "NOT FOUND", request)
    result_data = curr_parking.__dict__.copy()
    result_data.pop('_sa_instance_state', None)
    return success_response (status.HTTP_200_OK, "TÌm thấy vị trí đỗ xe", result_data, request)