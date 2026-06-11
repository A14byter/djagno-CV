from django.db import models

class Resuem(models.Model):
    def __str__(self):
        return self.name


    name=models.CharField(max_length=20)
    last_name=models.CharField(max_length=20)
    age=models.CharField(max_length=3)
    phone_number=models.CharField(max_length=11)
    education=models.CharField(max_length=50)
    biography=models.TextField(max_length=1000)
    sumuury=models.TextField(max_length=1000)
