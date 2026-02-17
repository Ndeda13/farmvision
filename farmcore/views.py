from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import random
from .models import Farm, CropHealthRecord
from .forms import HealthCheckForm

def home(request):
    context = {'features': [
        {'name': 'Crop Diagnosis', 'icon': '🔍', 'desc': 'Upload photos for AI analysis'},
        {'name': 'Satellite Monitoring', 'icon': '🛰️', 'desc': 'View NDVI crop health maps'},
        {'name': 'Weather Advisory', 'icon': '🌦️', 'desc': 'Get localized forecasts'},
        {'name': 'Voice Assistant', 'icon': '🎤', 'desc': 'Ask questions in your language'},
    ]}
    return render(request, 'farmcore/home.html', context)

def diagnose(request):
    if request.method == 'POST':
        form = HealthCheckForm(request.POST, request.FILES)
        if form.is_valid():
            health_record = form.save(commit=False)
            health_record.health_status = 'good'
            health_record.ndvi_value = round(random.uniform(0.5, 0.9), 2)
            health_record.recommendation = "Crop appears healthy. Maintain current practices."
            
            # Only try to link to a farm if user is authenticated and has farms
            if request.user.is_authenticated:
                farm = Farm.objects.filter(farmer__user=request.user).first()
                if farm:
                    health_record.farm = farm
            
            health_record.save()
            messages.success(request, f'Analysis complete! NDVI: {health_record.ndvi_value}')
            return redirect('diagnosis_result', record_id=health_record.id)
    else:
        form = HealthCheckForm()
    return render(request, 'farmcore/diagnose.html', {'form': form})

def diagnosis_result(request, record_id):
    record = get_object_or_404(CropHealthRecord, id=record_id)
    return render(request, 'farmcore/diagnosis_result.html', {'record': record})

def farm_map(request):
    """Interactive farm map"""
    if request.user.is_authenticated:
        farms = Farm.objects.filter(farmer__user=request.user)
    else:
        farms = Farm.objects.none()  # empty queryset for anonymous users
    
    # Generate mock satellite data for demo
    farm_data = []
    for farm in farms:
        farm_data.append({
            'name': farm.name,
            'lat': float(farm.latitude) if farm.latitude else -1.286389,
            'lng': float(farm.longitude) if farm.longitude else 36.817223,
            'crop': farm.get_crop_type_display(),
            'health': random.choice(['good', 'moderate', 'poor']),
            'ndvi': round(random.uniform(0.3, 0.9), 2)
        })
    
    context = {
        'farms': farms,
        'farm_data_json': json.dumps(farm_data),
        'map_center': {'lat': -1.286389, 'lng': 36.817223}  # Nairobi coordinates
    }
    return render(request, 'farmcore/map.html', context)

def weather_forecast(request):
    forecast = [
        {'day': 'Today', 'temp': '28°C', 'condition': 'Partly Cloudy', 'rain': '20%', 'advice': 'Good day for spraying'},
        {'day': 'Tomorrow', 'temp': '26°C', 'condition': 'Light Rain', 'rain': '60%', 'advice': 'Delay fertilizer application'},
        {'day': 'Day 3', 'temp': '29°C', 'condition': 'Sunny', 'rain': '10%', 'advice': 'Ideal for harvesting'},
        {'day': 'Day 4', 'temp': '27°C', 'condition': 'Cloudy', 'rain': '40%', 'advice': 'Monitor for pest activity'},
    ]
    return render(request, 'farmcore/weather.html', {'forecast': forecast})

@csrf_exempt
def voice_assistant(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            query = data.get('query', '').lower()
            if 'hello' in query:
                response = "Hello! I'm your AI Agriculture Officer. How can I help?"
            else:
                response = "I understand you're asking about farming. For detailed advice, check the relevant section."
            return JsonResponse({'response': response})
        except:
            return JsonResponse({'error': 'Invalid request'}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)