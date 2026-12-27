from django.db import models
class Patient(models.Model):
    GENDER_CHOICES=[
        ('Male','Male'),
        ('Female','Female'),
        ('Other','Other')
    ]
    patient_id=models.CharField(
        max_length=20,
        unique=True
    )
    full_name=models.CharField(
        max_length=100
    )
    age=models.PositiveIntegerField()
    gender=models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )
    phone=models.CharField(
        max_length=15
    )
    email=models.EmailField(
        blank=True,
        null=True
    )
    address=models.TextField()
    registration_date=models.DateTimeField(
        auto_now_add=True
    )
    def __str__(self):
        return self.full_name
