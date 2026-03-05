from pydantic import BaseModel
from typing import Optional
from datetime import date
from .models import RoleChoices, TypeChoices

class UserProfileOutSchema(BaseModel):
    id: int
    age: int
    phone_nimber: str
    avatar: Optional[str]
    role: RoleChoices
    created_at: date

class UserProfileInputSchema(BaseModel):
    id: int
    age: int
    phone_nimber: str
    avatar: Optional[str]
    role: RoleChoices
    created_at: date

class UserLoginSchema(BaseModel):
    id: int
    role: RoleChoices
    created_at: date


class UserLogoutSchema(BaseModel):
    id: int
    role: RoleChoices
    created_at: date

class RegionOutSchema(BaseModel):
    id: int
    region_name: str
    region_image: str

class RegionInputSchema(BaseModel):
    id: int
    region_name: str
    region_image: str

class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str

class CityInputSchema(BaseModel):
    id: int
    city_name: str
    city_image: str

class PropertyOutSchema(BaseModel):
    id: int
    title: str
    description: str
    type: TypeChoices
    region: str
    city: str
    seller: str
    price: int
    district: str
    address: str
    room: int
    floor: int
    documents: str
    condition: str
    total_floor: int
    is_active: str
    created_date: date

class PropertyInputSchema(BaseModel):
    id: int
    title: str
    description: str
    type: TypeChoices
    region: str
    city: str
    seller: str
    price: int
    district: str
    address: str
    room: int
    floor: int
    documents: str
    condition: str
    total_floor: int
    is_active: str
    created_date: date


class PropertyImageOutSchema(BaseModel):
    id: int
    property_id: int
    property_image: str

class PropertyImageInputSchema(BaseModel):
    id: int
    property_id: int
    property_image: str

class ReviewOutSchema(BaseModel):
    id: int
    property_id: int
    user_id: int
    rating: int
    comment: str
    created_date: date

class ReviewInputSchema(BaseModel):
    id: int
    property_id: int
    user_id: int
    rating: int
    comment: str
    created_date: date