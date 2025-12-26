import hashlib
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import Trip, TripCreate
from security import get_current_user

router = APIRouter(prefix="/trips", tags=["Trips"])


def generate_row_id(trip: TripCreate) -> str:
    raw = str(trip.dict())
    return hashlib.md5(raw.encode()).hexdigest()


@router.post("")
def create_trip(
    trip: TripCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    row_id = trip.row_id or generate_row_id(trip)

    new_trip = Trip(**trip.dict(exclude={"row_id"}), row_id=row_id)

    try:
        db.add(new_trip)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Trip already exists")

    return {"message": "Trip inserted", "row_id": row_id}


@router.get("")
def get_trips(
    db: Session = Depends(get_db),
    limit: int = Query(10, le=10)
):
    return db.exec(
        select(Trip)
        .order_by(Trip.tpep_pickup_datetime.desc())
        .limit(limit)
    ).all()
