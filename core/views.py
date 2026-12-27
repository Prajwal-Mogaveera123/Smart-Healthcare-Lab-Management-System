
from django.shortcuts import render

from patients.models import Patient
from labtests.models import (
    LabTest,
    PatientTestAssignment,
    LabTestBilling
)


def home(request):

    # Patient Statistics
    total_patients = Patient.objects.count()

    # Laboratory Test Statistics
    total_lab_tests = LabTest.objects.count()

    # Patient Test Assignment Statistics
    total_assignments = PatientTestAssignment.objects.count()

    pending_assignments = PatientTestAssignment.objects.filter(
        status='Pending'
    ).count()

    completed_assignments = PatientTestAssignment.objects.filter(
        status='Completed'
    ).count()

    # Billing Statistics
    total_bills = LabTestBilling.objects.count()

    total_revenue = sum(
        bill.amount
        for bill in LabTestBilling.objects.filter(
            payment_status='Paid'
        )
    )

    pending_payments = LabTestBilling.objects.filter(
        payment_status='Pending'
    ).count()

    context = {
        'total_patients': total_patients,
        'total_lab_tests': total_lab_tests,
        'total_assignments': total_assignments,
        'pending_assignments': pending_assignments,
        'completed_assignments': completed_assignments,
        'total_bills': total_bills,
        'total_revenue': total_revenue,
        'pending_payments': pending_payments,
    }

    return render(
        request,
        'core/dashboard.html',
        context
    )
