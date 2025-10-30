from django.db import models


# Create your models here.

class employee_data(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField 
    cmp_id = models.IntegerField()
    salary = models.FloatField()

    