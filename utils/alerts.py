
import time, random
def generate_alerts():
    levels = ['info','warning','critical']
    templates = [
        'Pest risk increase reported - sector {sector}',
        'Irrigation failure reported - sector {sector}',
        'Market volatility for crop {crop}',
        'Satellite notice: possible disease outbreak'
    ]
    alerts = []
    for i in range(8):
        alerts.append({
            'id': i,
            'timestamp': int(time.time()) - i*90,
            'level': random.choice(levels),
            'title': random.choice(templates).format(sector=random.randint(1,12), crop=random.choice(['rice','wheat','maize']))
        })
    return alerts
