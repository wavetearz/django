from django.contrib import admin
from django.urls import include, path
from weather import views as weather_views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('contact/', views.contact_view, name='contact'),
    path('about/', views.about_view, name='about'),
    path('about-me/', views.about_view, name='about_me'),
    path('sequences/', views.sequences_view, name='sequences'),
    path('news/', include('news.urls')),
    path('weather', weather_views.weather_view, name='weather_home'),
    path('weather/', include('weather.urls')),
]
