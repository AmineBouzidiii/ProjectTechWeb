from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    pass 

class Specialty (models.Model) :
    name=models.CharField(max_length=100)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta:
            verbose_name="Specialty"
            verbose_name_plural="Specialties"
    def __str__(self):
        return f"{self.name} {self.description}"

   

class Doctor(User):
    license_number = models.CharField(max_length=6,unique=True)
    phone=models.CharField(max_length=8)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    #specialities=models.ManyToManyField( "AccountApp.Specialty",)
    specialities=models.ManyToManyField( 
        "Specialty",
        related_name="doctors",
        )
    class Meta:
        verbose_name="Doctor"
        verbose_name_plural="Doctors"
    


class Patient(User):
    national_id=models.CharField(max_length=8,unique=True)
    phone=models.CharField(max_length=8)
    birth_date= models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name="Patient"
        verbose_name_plural="Patients" 

def __str__(self):
    return f"{self.specialties} {self.username} {self.email} {self.first_name} {self.last_name}"