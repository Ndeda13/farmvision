from django.urls import path
from . import views

app_name = 'farmcore'   

urlpatterns = [
    path('', views.home, name='home'),
    path('diagnose/', views.diagnose, name='diagnose'),
    path('diagnosis/<int:record_id>/', views.diagnosis_result, name='diagnosis_result'),
    path('map/', views.farm_map, name='map'),            
    path('weather/', views.weather_forecast, name='weather'),
    path('api/voice/', views.voice_assistant, name='voice_assistant'),
]