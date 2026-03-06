from rest_framework import serializers
from .models import Country

class CountrySerializer:
    model = Country
    fields = ("id", "name", "created_at", "updated_at")