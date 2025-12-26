from fastapi import FastAPI
from database import create_db_and_tables
from routers.auth import router as auth_router
from routers.trips import router as trips_router
import uvicorn

app = FastAPI(title="Taxi Trip API")

create_db_and_tables()

app.include_router(auth_router)
app.include_router(trips_router)

@app.get("/")
def root():
    return {"status": "API running"}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8001,
        reload=True
    )
