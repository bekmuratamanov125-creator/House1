from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_project.databese.models import UserProfile
from my_project.databese.db import SessionLocal
from my_project.databese.schema import UserProfileInputSchema, UserLoginSchema, UserLogoutSchema
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_password_hash(password):
    return pwd_context.hash(password)

def verify_password(password, hashed_password):
    return pwd_context.verify(password, hashed_password)


@auth_router.post("/register/", response_model=dict)
async def register(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    username_db = db.query(UserProfile).filter(UserProfile.username == user.username).first()
    email_db = db.query(UserProfile).filter(UserProfile.email == user.email).first()
    if username_db and email_db:
        raise HTTPException(status_code=400, detail='username or email already exists')
    hash_password = get_password_hash(user.password)
    new_db = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        password=hash_password,
        age=user.age,
        avatar=user.avatar,
        status=user.status,
        phone_number=user.phone_number,
    )

    db.add(new_db)
    db.commit()
    db.refresh(new_db)
    return {'massage': "Вы зарегестрированы!" }


@auth_router.post("/login/", response_model=dict)
async def login(user: UserLoginSchema, db: Session = Depends(get_db)):
    username2_db = db.query(UserProfile).filter(UserProfile.username == user.username).first()
    email2_db = db.query(UserProfile).filter(UserProfile.email == user.email).first()
    if not username2_db or not email2_db or not verify_password(user.password, user.hashed_password):
        raise HTTPException(detail='нет такого аккаунта!', status_code=400)
    return {'massage': 'Есть доступ!'}




@auth_router.post("/logout/", response_model=dict)
async def logout(user: UserLogoutSchema, db: Session = Depends(get_db)):
    username3_db = db.query(UserProfile).filter(UserProfile.username == user.username).first()
    email3_db = db.query(UserProfile).filter(UserProfile.email == user.email).first()
    if not username3_db or not email3_db or not verify_password(user.password, user.hashed_password):
        raise HTTPException(detail='нет такого аккаунта!', status_code=400)
    return {'massage': 'Есть доступ!'}
