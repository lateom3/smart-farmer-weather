from .models import Alert

def check_alerts(weather, farm_id, db):
    alerts = []

    if weather["rain"] > 2:
        alerts.append("🌧 Rain expected — avoid irrigation")

    if weather["humidity"] > 80:
        alerts.append("💧 High humidity — disease risk")

    for msg in alerts:
        db.add(Alert(message=msg, farm_id=farm_id))

    db.commit()
