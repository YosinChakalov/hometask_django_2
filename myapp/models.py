from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=50)
    price = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    
class Activitylog(models.Model):
    user = models.CharField(max_length=50)
    activity = models.CharField(max_length=50)
    title=models.CharField(max_length=50,default='none')

    def __str__(self):
        return self.activity
