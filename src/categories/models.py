from django.db import models
from quiz.models import Exam

class Category(models.Model):

    """Category for grouping exams"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Nombre")
    description = models.TextField(blank=True, verbose_name="Descripción")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Icono (Bootstrap/Iconos)")

    exams = models.ManyToManyField(Exam, related_name="categories", blank=True)

    def __str__(self):
        return self.name
