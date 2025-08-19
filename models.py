from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)       # Student ka naam (max 100 chars)
    email = models.EmailField(unique=True)        # Unique email address
    age = models.IntegerField()                   # Student ki age (number)

    def _str_(self):
        return self.name                           # Admin panel me name dikhane ke liye
