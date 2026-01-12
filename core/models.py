from django.db import models
class student_registions(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    email=models.EmailField(max_length=30)
    gender =models.CharField(max_length=7)
