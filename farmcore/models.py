from django.db import models
from django.contrib.auth.models import User

class Farmer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    language = models.CharField(max_length=10, default='en')
    location = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.user.get_full_name()

class Farm(models.Model):
    CROP_TYPES = [
        ('maize', 'Maize'),
        ('coffee', 'Coffee'),
        ('tomato', 'Tomato'),
        ('vegetable', 'Mixed Vegetables'),
    ]
    
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    crop_type = models.CharField(max_length=50, choices=CROP_TYPES)
    area_hectares = models.FloatField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_crop_type_display()})"

class CropHealthRecord(models.Model):
    HEALTH_STATUS = [
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('moderate', 'Moderate'),
        ('poor', 'Poor'),
        ('critical', 'Critical'),
    ]
    
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE)
    recorded_at = models.DateTimeField(auto_now_add=True)
    ndvi_value = models.FloatField(null=True, blank=True)
    soil_moisture = models.FloatField(null=True, blank=True)
    health_status = models.CharField(max_length=20, choices=HEALTH_STATUS)
    issues_detected = models.TextField(blank=True)
    recommendation = models.TextField(blank=True)

    class Meta:
        ordering = ['-recorded_at']

    def __str__(self):
        return f"{self.farm.name} - {self.health_status}"