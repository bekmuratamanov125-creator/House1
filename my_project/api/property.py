from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_project.databese.db import SessionLocal
from my_project.databese.models import Property
from my_project.databese.schema import PropertyOutSchema, PropertyInputSchema
from typing import List

property_router = APIRouter(prefix="/property", tags=["Property"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@property_router.post("/property", response_model=PropertyOutSchema)
async def create(property1: PropertyInputSchema, db: Session = Depends(get_db)):
    property1_db = Property(**property1.dict())
    db.add(property1_db)
    db.commit()
    db.refresh(property1_db)
    return property1_db


@property_router.get("/", response_model=List[PropertyOutSchema])
async def list_property1(db: Session = Depends(get_db)):
    return db.query(Property).all()


@property_router.get("/{property_id}", response_model=PropertyOutSchema)
async def detail_property1(property1_id: int, db: Session = Depends(get_db)):
    property1_db = db.query(Property).filter(Property.id == property1_id).first()
    if not property1_db:
        raise HTTPException(status_code=400, detail="Мындай маалымат жок")
    return property1_db


@property_router.put("/{property_id}", response_model=dict)
async def update_property1(user: PropertyInputSchema, property_id: int, db: Session = Depends(get_db)):
    property1_db = db.query(Property).filter(Property.id == property_id).first()
    if not property1_db:
        raise HTTPException(detail='mynday malumat jok', status_code=400)

    for property1_key, property1_value in user.dict().items():
        setattr(property1_db, property1_key, property1_value)

    db.add(property1_db)
    db.commit()
    db.refresh(property1_db)
    return {'massage': "пользователь озгорду"}


@property_router.delete("/", response_model=dict)
async def delete_user(property_id: int, db: Session = Depends(get_db)):
    property1_db = db.query(Property).filter(Property.id == property_id).first()
    if not property1_db:
        raise HTTPException(detail='mynday malumat jok', status_code=400)
    db.delete(property1_db)
    db.commit()
    return {'massage': "Маалымат очурулду "}