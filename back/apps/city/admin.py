from django.contrib import admin
from .models import City
from django.db import models
from unfold.admin import ModelAdmin

class CityAdmin(ModelAdmin):
    list_display = ("name", "country", "created_at", "updated_at")
    formfield_overrides = {
        models.TextField: {"widget": admin.widgets.AdminTextareaWidget},
    }

admin.site.register(City, CityAdmin)
