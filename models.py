from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field


# ===================== USERS =====================
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    password_hash: str
    email: Optional[str] = None


class UserRegister(SQLModel):
    username: str
    password: str
    email: Optional[str] = None


class UserLogin(SQLModel):
    username: str
    password: str


# ===================== TRIPS (DB TABLE) =====================
class Trip(SQLModel, table=True):
    __tablename__ = "trips"

    id: Optional[int] = Field(default=None, primary_key=True)

    VendorID: int
    tpep_pickup_datetime: datetime
    tpep_dropoff_datetime: datetime
    passenger_count: float
    trip_distance: float
    RatecodeID: float
    store_and_fwd_flag: str

    PULocationID: int
    DOLocationID: int
    payment_type: int

    fare_amount: float
    extra: float
    mta_tax: float
    tip_amount: float
    tolls_amount: float
    improvement_surcharge: float
    total_amount: float
    congestion_surcharge: float
    Airport_fee: float

    row_id: str = Field(index=True, unique=True)


# ===================== TRIPS (REQUEST MODEL) =====================
class TripCreate(SQLModel):
    VendorID: int
    tpep_pickup_datetime: datetime
    tpep_dropoff_datetime: datetime
    passenger_count: float
    trip_distance: float
    RatecodeID: float
    store_and_fwd_flag: str

    PULocationID: int
    DOLocationID: int
    payment_type: int

    fare_amount: float
    extra: float
    mta_tax: float
    tip_amount: float
    tolls_amount: float
    improvement_surcharge: float
    total_amount: float
    congestion_surcharge: float
    Airport_fee: float

    row_id: Optional[str] = None
