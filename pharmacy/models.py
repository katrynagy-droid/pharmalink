from django.db import models

class Pharmacy(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    address = models.CharField(max_length=20)
    
