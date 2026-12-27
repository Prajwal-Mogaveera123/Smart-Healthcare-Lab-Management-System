
from django.db import models
from patients.models import Patient


# Laboratory Test Model
class LabTest(models.Model):

    CATEGORY_CHOICES = [
        ('Blood Test', 'Blood Test'),
        ('Urine Test', 'Urine Test'),
        ('Sugar Test', 'Sugar Test'),
        ('Other', 'Other'),
    ]

    test_id = models.CharField(max_length=20, unique=True)
    test_name = models.CharField(max_length=100)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.test_name


# Patient Laboratory Test Assignment Model
class PatientTestAssignment(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Sample Collected', 'Sample Collected'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT,
        related_name='test_assignments'
    )

    lab_test = models.ForeignKey(
        LabTest,
        on_delete=models.PROTECT,
        related_name='patient_assignments'
    )

    assigned_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.patient.full_name} - {self.lab_test.test_name}"


# Laboratory Test Result Model
class LabTestResult(models.Model):

    assignment = models.OneToOneField(
        PatientTestAssignment,
        on_delete=models.CASCADE,
        related_name='result'
    )

    result_value = models.TextField()
    unit = models.CharField(max_length=50, blank=True)
    reference_range = models.CharField(max_length=100, blank=True)
    remarks = models.TextField(blank=True)
    result_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Result - {self.assignment.patient.full_name} - {self.assignment.lab_test.test_name}"


# Laboratory Test Billing Model
class LabTestBilling(models.Model):

    PAYMENT_STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('Cash', 'Cash'),
        ('UPI', 'UPI'),
        ('Card', 'Card'),
    ]

    assignment = models.OneToOneField(
        PatientTestAssignment,
        on_delete=models.PROTECT,
        related_name='billing'
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='Pending'
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        blank=True
    )

    bill_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bill - {self.assignment.patient.full_name} - {self.amount}"
