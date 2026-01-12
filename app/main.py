from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from .database import engine
from .models import Base
from .schemas import UserCreate, UserLogin
from .routes import register, login, today_weather, get_current_user, get_db, get_alerts
from .cron import start

# Create tables
Base.metadata.create_all(bind=engine)

# Create app
app = FastAPI(title="Smart Farmer Weather API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start background scheduler
start()

@app.get("/")
def root():
    return {"status": "Farmer Weather API is running"}

@app.post("/register")
def register_api(user: UserCreate, db=Depends(get_db)):
    return register(user, db)

@app.post("/login")
def login_api(user: UserLogin, db=Depends(get_db)):
    return login(user, db)

@app.get("/weather/today")
def weather_api(user=Depends(get_current_user), db=Depends(get_db)):
    return today_weather(user, db)

@app.get("/alerts")
def alerts_api(user=Depends(get_current_user), db=Depends(get_db)):
    return get_alerts(user, db)
