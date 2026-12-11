from django.contrib import admin

from .models import Career


@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "difficulty_level",
        "demand_level",
        "is_active",
    )
    list_filter = (
        "category",
        "difficulty_level",
        "demand_level",
        "is_active",
    )
    search_fields = (
        "name",
        "category",
        "description",
    )