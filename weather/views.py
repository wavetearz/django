from django.shortcuts import render
from .services import get_weather_data

def weather_view(request, city="poznan"):
    context = {'city': city, 'weather': get_weather_data(city)}
    return render(request, 'weather/weather.html', context)