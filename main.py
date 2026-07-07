from fastapi import FastAPI, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db, Base, engine
from model import ParkingSLotModel, ParkingSchema
from parking_services import add_parking, get_all_parking, get_parking_by_id

app = FastAPI()
Base.metadata.create_all(bind= engine)


@app.get("/test_connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "Kết nối thành công!"
        }
    except Exception as e:
        raise HTTPException (
            status_code= 404,
            detail= "Chưa kết nối được !"
        )
    
@app.post("/parking_slots")
def create_parking(parking: ParkingSchema, request: Request, db: Session = Depends(get_db)):
    result = add_parking(db, parking, request)
    return result

@app.get("/parking")
def get_all(db: Session = Depends(get_db)):
    result = get_all_parking(db)
    return result

@app.get("/parkings/{slot_find}")
def get_by_id(slot_find: str, request: Request, db: Session = Depends(get_db)):
    result = get_parking_by_id(db, request, slot_find)
    return result