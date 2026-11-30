from django.db import models
from AccountApp.models import Doctor
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.

class Appointement(models.Model):
    reason=models.TextField()
    prescription=models.FileField(
        blank=True,
        upload_to='prescriptions/'
    )
    class Status(models.TextChoices):
        PENDING="PENDING","En attente"
        CONFIRMED="CONFIRMED" ,"Confirmé"
        CANCELLED="CANCELED" , "Annulé"
    status= models.CharField(max_length=10,choices=Status.choices,default="PENDING")
    duration_minutes=models.PositiveBigIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    appointement_date=models.DateField()
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name="appointements")
    patient=models.ForeignKey("AccountApp.Patient",on_delete=models.CASCADE,related_name="appointements")

    def clean(self):
        if self.appointement_date <= timezone.now().date():
            raise ValidationError("la date du rendez-vous ne peut pas être dans le passé")

    class Meta:
        ordering=["-appointement_date"]
        constraints= [
            models.UniqueConstraint(
                fields=["doctor","appointement_date"],
                name="unicite_patient_doctor_date",
                violation_error_message="ce docteur posséde un rdv avec cette date"
            )
        ]

    def __str__(self):
        return f"Rendez-vous du patient {self.patient.username} avec le docteur {self.doctor.username} le {self.appointement_date}"