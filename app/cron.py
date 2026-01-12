from apscheduler.schedulers.background import BackgroundScheduler
from .database import SessionLocal
from .models import Farm
from .weather import get_weather
from .alerts import check_alerts

def run_daily_alerts():
    db = SessionLocal()
    farms = db.query(Farm).all()

    for farm in farms:
        data = get_weather(farm.latitude, farm.longitude)
        check_alerts(data, farm.id, db)

    db.close()

def start():
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_daily_alerts, "cron", hour=8)  # every day at 6 AM
    scheduler.start()
