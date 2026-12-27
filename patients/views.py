
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.db.models import Q

from .forms import PatientRegistrationForm
from .models import Patient
from labtests.models import PatientTestAssignment, LabTestResult


# Patient Registration
def register_patient(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()

                messages.success(request, 'Patient registered successfully!')
                return redirect('register_patient')

            except IntegrityError:
                messages.error(request, 'This Patient ID already exists. Please use another ID.')
    else:
        form = PatientRegistrationForm()

    return render(request, 'patients/register.html', {'form': form})


# Patient List and Advanced Search
def patient_list(request):
    search_query = request.GET.get('search', '').strip()
    patients = Patient.objects.all().order_by('-id')

    if search_query:
        patients = patients.filter(
            Q(full_name__icontains=search_query) |
            Q(patient_id__icontains=search_query) |
            Q(phone__icontains=search_query)
        )

    return render(request, 'patients/patient_list.html', {
        'patients': patients,
        'search_query': search_query
    })


# View Patient Details
def patient_details(request, id):
    patient = get_object_or_404(Patient, id=id)

    return render(request, 'patients/patient_details.html', {
        'patient': patient
    })


# Edit Patient Information
def edit_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST, instance=patient)

        if form.is_valid():
            form.save()
            messages.success(request, 'Patient information updated successfully!')
            return redirect('patient_list')
    else:
        form = PatientRegistrationForm(instance=patient)

    return render(request, 'patients/edit_patient.html', {
        'form': form,
        'patient': patient
    })


# Delete Patient
def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        try:
            patient.delete()
            messages.success(request, 'Patient deleted successfully!')
            return redirect('patient_list')

        except IntegrityError:
            messages.error(request, 'This patient has test assignments and cannot be deleted.')
            return redirect('patient_list')

    return render(request, 'patients/delete_patient.html', {
        'patient': patient
    })


# Patient Dashboard
def dashboard(request):
    total_patients = Patient.objects.count()
    male_patients = Patient.objects.filter(gender='Male').count()
    female_patients = Patient.objects.filter(gender='Female').count()

    recent_patients = Patient.objects.order_by('-registration_date')[:5]

    context = {
        'total_patients': total_patients,
        'male_patients': male_patients,
        'female_patients': female_patients,
        'recent_patients': recent_patients,
    }

    return render(request, 'patients/dashboard.html', context)


# Patient-wise Laboratory Test History
def patient_test_history(request, id):
    patient = get_object_or_404(Patient, id=id)

    assignments = PatientTestAssignment.objects.filter(
        patient=patient
    ).select_related('patient', 'lab_test').order_by('-assigned_date')

    total_tests = assignments.count()
    completed_tests = assignments.filter(status='Completed').count()
    pending_tests = assignments.filter(status='Pending').count()

    context = {
        'patient': patient,
        'assignments': assignments,
        'total_tests': total_tests,
        'completed_tests': completed_tests,
        'pending_tests': pending_tests,
    }

    return render(request, 'patients/patient_test_history.html', context)


# Generate Patient Laboratory Report
def patient_lab_report(request, id):
    patient = get_object_or_404(Patient, id=id)

    assignments = PatientTestAssignment.objects.filter(
        patient=patient
    ).select_related('lab_test').order_by('-assigned_date')

    report_records = []

    for assignment in assignments:
        try:
            result = assignment.result
        except LabTestResult.DoesNotExist:
            result = None

        report_records.append({
            'assignment': assignment,
            'result': result
        })

    context = {
        'patient': patient,
        'report_records': report_records,
    }

    return render(request, 'patients/patient_lab_report.html', context)
