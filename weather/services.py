from datetime import datetime
import requests
from django.utils import timezone


def get_weather_data(city):
    try:
        response = requests.get(f'https://wttr.in/{city}?format=j1')
        response.raise_for_status()
        payload = response.json()

        current = payload['current_condition'][0]
        weather_days = payload.get('weather', [])
        date_string = weather_days[0].get('date') if weather_days else None
        observation_date = (
            datetime.strptime(date_string, '%Y-%m-%d').date()
        )

        return {
            'city': city,
            'temperature': current['temp_C'],
            'pressure': current['pressure'],
            'observation_date': observation_date,
            'observation_time': current.get('observation_time'),
        }
    except (requests.RequestException):
        return {'city': city, 'error': 'Weather data is currently unavailable.'}