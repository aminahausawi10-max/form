from django.db import models

class Teacher(models.Model):
    full_name = models.CharField(max_length=34)
    qualification = models.CharField(max_length=4)
    phone=models.IntegerField()
    subject=models.CharField(max_length=10)
    email=models.EmailField()
    gender=models.CharField(max_length=1)


    def __str__(self):
        return self.full_name


