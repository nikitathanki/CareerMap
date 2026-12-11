from django.db import models


class Career(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField()
    category = models.CharField(max_length=100)
    difficulty_level = models.CharField(max_length=50)
    average_salary = models.CharField(max_length=100, blank=True)
    demand_level = models.CharField(max_length=50, blank=True)
    required_education = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name