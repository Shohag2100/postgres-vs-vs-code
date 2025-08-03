from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100, verbose_name="student name")
    email = models.EmailField(max_length=277, verbose_name="student email")
  
    def __str__(self):
        return str(self.id)
