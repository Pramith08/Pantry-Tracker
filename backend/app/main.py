from fastapi import Depends, FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Location

app = FastAPI(title="Pantry Tracker")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/locations")
def list_locations(db: Session = Depends(get_db)):
    rows = db.scalars(select(Location)).all()
    return [{"id": row.id, "name": row.name} for row in rows]