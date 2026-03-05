from typing import Optional, List
from sqlalchemy import Integer, String, Enum, Date, DateTime, Text, ForeignKey
from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import Enum as PyEnum
from datetime import date, datetime


class Region(Base):
    __tablename__ = "region"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_name: Mapped[str] = mapped_column(String)
    region_image: Mapped[str] = mapped_column(String)

    properties: Mapped[list["Property"]] = relationship(
        "Property", back_populates="region"
    )

class City(Base):
    __tablename__ = "city"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String)
    city_image: Mapped[str] = mapped_column(String)

    properties: Mapped[list["Property"]] = relationship(
        "Property", back_populates="city"
    )

class RoleChoices(str,PyEnum):
    Seller = 'Seller'
    Buyer = 'Buyer'
    Admin = 'Admin'

class UserProfile(Base):
    __tablename__ = "profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    age: Mapped[int] = mapped_column(Integer)
    phone_number: Mapped[str] = mapped_column(String)
    avatar: Mapped[str] = mapped_column(String)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices))
    created_at: Mapped[date] = mapped_column(Date, default=date.today)

    user_review: Mapped[List["Review"]] = relationship(
        "Review",
        back_populates="user",
        cascade="all, delete-orphan"
    )
    properties: Mapped[list["Property"]] = relationship(
        "Property",
        back_populates="seller"
    )

class TypeChoices(str,PyEnum):
    floor = 'Floor'
    house = 'House'
    apartment = 'Apartment'


class Property(Base):
    __tablename__ = "property"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text)
    type: Mapped[TypeChoices] = mapped_column(Enum(TypeChoices), default=TypeChoices.floor)
    region: Mapped["Region"] = relationship("Region", back_populates="properties")
    city: Mapped["City"] = relationship("City", back_populates="properties")
    seller: Mapped["UserProfile"] = relationship(
        "UserProfile",
        back_populates="properties"
    )
    price: Mapped[int] = mapped_column(Integer)
    district: Mapped[int] = mapped_column(Integer)
    address: Mapped[str] = mapped_column(String)
    room: Mapped[int] = mapped_column(Integer)
    floor: Mapped[int] = mapped_column(Integer)
    documents: Mapped[str] = mapped_column(String)
    condition: Mapped[str] = mapped_column(String)
    total_floor: Mapped[int] = mapped_column(Integer)
    is_active: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    property_image: Mapped[List["PropertyImage"]] = relationship("PropertyImage",
                                                                 back_populates="property",
                                                                 cascade="all, delete-orphan"
                                                                 )
    property_review: Mapped[List["Review"]] = relationship(
        "Review",
        back_populates="property",
        cascade="all, delete-orphan"
    )


class PropertyImage(Base):
    __tablename__ = "property_image"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property_id: Mapped[Property] = mapped_column(ForeignKey("property.id"))
    property_image: Mapped[str] = mapped_column(String)

    property: Mapped["Property"] = relationship(
        "Property",
        back_populates="property_image"
    )


class Review(Base):
    __tablename__ = "review"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("property.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("profile.id"))
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)

    property: Mapped["Property"] = relationship(
        "Property",
        back_populates="property_review"
    )

    user: Mapped["UserProfile"] = relationship(
        "UserProfile",
        back_populates="user_review"
    )

    created_date: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)