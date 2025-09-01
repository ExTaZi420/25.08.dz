from django.db import models

# Create your models here.
class Boking(models.Model):
    name = models.CharField(max_length=50)
    author = models.CharField(max_length=20)
    year_push = models.IntegerField()
     