from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_project.databese.db import SessionLocal
from my_project.databese.models import City
from my_project.databese.schema import CityOutSchema, CityInputSchema
from typing import List

city_router = APIRouter(prefix="/city", tags=["City"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@city_router.post("/city", response_model=CityOutSchema)
async def create(city: CityInputSchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get("/", response_model=List[CityOutSchema])
async def list_city(db: Session = Depends(get_db)):
    return db.query(City).all()


@city_router.get("/{city_id}", response_model=CityOutSchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(status_code=400, detail="Мындай маалымат жок")
    return city_db


@city_router.put("/{city_id}", response_model=dict)
async def update_city(city: CityInputSchema, city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(detail='mynday malumat jok', status_code=400)

    for city_key, city_value in city.dict().items():
        setattr(city_db, city_key, city_value)

    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return {'massage': "пользователь озгорду"}


@city_router.delete("/", response_model=dict)
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(detail='mynday malumat jok', status_code=400)
    db.delete(city_db)
    db.commit()
    return {'massage': "Маалымат очурулду "}