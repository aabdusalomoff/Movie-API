from django.db import models

from django.db import models


class Movie(models.Model):
    name = models.CharField(max_length=150)
    rejissor = models.CharField(max_length=150)
    published_year = models.IntegerField()
    duration = models.IntegerField()
    rating = models.FloatField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
