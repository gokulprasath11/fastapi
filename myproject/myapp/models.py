from django.db import models

# Create your models here.
class emplyoeedetails(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    department = models.CharField(max_length=100)