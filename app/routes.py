from fastapi import Depends, HTTPException, Header
from sqlalchemy.orm import Session
from jose import jwt

from .database import SessionLocal
from .models import User, Farm, Weather, Alert
from .schemas import UserCreate, UserLogin
from .auth import hash_password, verify_password, create_token, SECRET_KEY, ALGORITHM
from .weather import get_weather


# ---------------- DB Dependency ----------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- AUTH ----------------

def register(user: UserCreate, db: Session):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(400, "Email already exists")

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    farm = Farm(
        latitude=user.latitude,
        longitude=user.longitude,
        user_id=new_user.id
    )

    db.add(farm)
    db.commit()

    return {"message": "Farmer registered"}


def login(user: UserLogin, db: Session):
    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_token({"user_id": db_user.id})

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# ---------------- JWT PROTECTION ----------------

def get_current_user(authorization: str = Header(...), db: Session = Depends(get_db)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid auth header")

    token = authorization.replace("Bearer ", "")
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

    user = db.query(User).get(payload["user_id"])
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


# ---------------- WEATHER ----------------

def today_weather(user: User, db: Session):
    farm = user.farm
    data = get_weather(farm.latitude, farm.longitude)
    from .alerts import check_alerts
    check_alerts(data, farm.id, db)


    record = Weather(
        temperature=data["temp"],
        humidity=data["humidity"],
        rain=data["rain"],
        description=data["description"],
        farm_id=farm.id
    )

    db.add(record)
    db.commit()

    return data
def get_alerts(user: User, db: Session):
    return db.query(Alert).filter(Alert.farm_id == user.farm.id).all()
