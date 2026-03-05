from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_project.databese.db import SessionLocal
from my_project.databese.models import UserProfile
from my_project.databese.schema import UserProfileInputSchema, UserProfileOutSchema
from typing import List

user_router = APIRouter(prefix="/user", tags=["UserProfile"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post("/user", response_model=UserProfileOutSchema)
async def create(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@user_router.get("/", response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@user_router.get("/{user_id}", response_model=UserProfileOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=400, detail="Мындай маалымат жок")
    return user_db


@user_router.put("/{user_id}", response_model=dict)
async def update_user(user: UserProfileInputSchema, user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='mynday malumat jok', status_code=400)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return {'massage': "пользователь озгорду"}


@user_router.delete("/", response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='mynday malumat jok', status_code=400)
    db.delete(user_db)
    db.commit()
    return {'massage': "Маалымат очурулду "}