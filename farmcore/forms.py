from django import forms
from .models import Farm, CropHealthRecord

class FarmForm(forms.ModelForm):
    class Meta:
        model = Farm
        fields = ['name', 'crop_type', 'area_hectares', 'latitude', 'longitude']

class HealthCheckForm(forms.ModelForm):
    image = forms.ImageField(required=False, help_text="Upload a photo of your crop for analysis")
    
    class Meta:
        model = CropHealthRecord
        fields = ['soil_moisture', 'issues_detected']