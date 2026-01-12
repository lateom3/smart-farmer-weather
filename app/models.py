from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    farm = relationship("Farm", back_populates="owner", uselist=False)

class Farm(Base):
    __tablename__ = "farms"
    id = Column(Integer, primary_key=True)
    latitude = Column(Float)
    longitude = Column(Float)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="farm")
class Weather(Base):
    __tablename__ = "weather"
    id = Column(Integer, primary_key=True)
    temperature = Column(Float)
    humidity = Column(Float)
    rain = Column(Float)
    description = Column(String)

    farm_id = Column(Integer, ForeignKey("farms.id"))
    
class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    message = Column(String)
    farm_id = Column(Integer, ForeignKey("farms.id"))
