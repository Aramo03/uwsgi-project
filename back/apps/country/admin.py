from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.contrib.forms.widgets import WysiwygWidget
from django.db import models

from .models import Country


class CountryAdmin(ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')

    formfield_overrides = {
        models.TextField: {'widget': WysiwygWidget},
    }


admin.site.register(Country, CountryAdmin)