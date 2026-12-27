
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .forms import LabTestForm, PatientTestAssignmentForm, LabTestResultForm
from .models import LabTest, PatientTestAssignment, LabTestResult

from .forms import LabTestForm, PatientTestAssignmentForm
from .models import LabTest, PatientTestAssignment

from .forms import LabTestForm, PatientTestAssignmentForm, LabTestResultForm, LabTestBillingForm
from .models import LabTest, PatientTestAssignment, LabTestResult, LabTestBilling


# Register Laboratory Test
def register_labtest(request):
    if request.method == 'POST':
        form = LabTestForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()
                messages.success(request, 'Laboratory test added successfully!')
                return redirect('register_labtest')
            except IntegrityError:
                messages.error(request, 'This Test ID already exists. Please use another ID.')
    else:
        form = LabTestForm()

    return render(request, 'labtests/register_labtest.html', {'form': form})


# View and Search Laboratory Tests
def labtest_list(request):
    search_query = request.GET.get('search', '').strip()
    tests = LabTest.objects.all().order_by('-id')

    if search_query:
        tests = tests.filter(
            Q(test_id__icontains=search_query) |
            Q(test_name__icontains=search_query) |
            Q(category__icontains=search_query)
        )

    return render(request, 'labtests/labtest_list.html', {
        'tests': tests,
        'search_query': search_query
    })


# Edit Laboratory Test
def edit_labtest(request, id):
    test = LabTest.objects.get(id=id)

    if request.method == 'POST':
        form = LabTestForm(request.POST, instance=test)
        if form.is_valid():
            form.save()
            messages.success(request, 'Laboratory test updated successfully!')
            return redirect('labtest_list')
    else:
        form = LabTestForm(instance=test)

    return render(request, 'labtests/edit_labtest.html', {
        'form': form,
        'test': test
    })


# Delete Laboratory Test
def delete_labtest(request, id):
    test = LabTest.objects.get(id=id)

    if request.method == 'POST':
        test.delete()
        messages.success(request, 'Laboratory test deleted successfully!')
        return redirect('labtest_list')

    return render(request, 'labtests/delete_labtest.html', {'test': test})


# Laboratory Test Dashboard
def labtest_dashboard(request):
    total_tests = LabTest.objects.count()
    blood_tests = LabTest.objects.filter(category='Blood Test').count()
    urine_tests = LabTest.objects.filter(category='Urine Test').count()
    sugar_tests = LabTest.objects.filter(category='Sugar Test').count()
    recent_tests = LabTest.objects.order_by('-created_date')[:5]

    context = {
        'total_tests': total_tests,
        'blood_tests': blood_tests,
        'urine_tests': urine_tests,
        'sugar_tests': sugar_tests,
        'recent_tests': recent_tests,
    }

    return render(request, 'labtests/labtest_dashboard.html', context)


# Patient Test Assignment List
def assignment_list(request):
    search_query = request.GET.get('search', '').strip()

    assignments = PatientTestAssignment.objects.select_related(
        'patient',
        'lab_test'
    ).order_by('-assigned_date')

    if search_query:
        assignments = assignments.filter(
            Q(patient__full_name__icontains=search_query) |
            Q(patient__patient_id__icontains=search_query) |
            Q(lab_test__test_name__icontains=search_query) |
            Q(lab_test__test_id__icontains=search_query) |
            Q(status__icontains=search_query)
        )

    return render(request, 'labtests/assignment_list.html', {
        'assignments': assignments,
        'search_query': search_query
    })


# Update Patient Test Status
def update_assignment_status(request, id):
    assignment = PatientTestAssignment.objects.get(id=id)

    if request.method == 'POST':
        new_status = request.POST.get('status')

        valid_statuses = [
            choice[0] for choice in PatientTestAssignment.STATUS_CHOICES
        ]

        if new_status in valid_statuses:
            assignment.status = new_status
            assignment.save(update_fields=['status'])
            messages.success(request, 'Test status updated successfully!')
            return redirect('assignment_list')

        messages.error(request, 'Invalid test status.')

    return render(request, 'labtests/update_assignment_status.html', {
        'assignment': assignment,
        'status_choices': PatientTestAssignment.STATUS_CHOICES
    })


# Assign Laboratory Test Through Website
def assign_test(request):
    if request.method == 'POST':
        form = PatientTestAssignmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Laboratory test assigned to patient successfully!'
            )
            return redirect('assignment_list')
    else:
        form = PatientTestAssignmentForm()

    return render(request, 'labtests/assign_test.html', {
        'form': form
    })

# Add or Update Laboratory Test Result
def add_test_result(request, assignment_id):

    assignment = get_object_or_404(
        PatientTestAssignment,
        id=assignment_id
    )

    try:
        result = assignment.result
    except LabTestResult.DoesNotExist:
        result = None

    if request.method == 'POST':

        form = LabTestResultForm(
            request.POST,
            instance=result
        )

        if form.is_valid():

            test_result = form.save(commit=False)
            test_result.assignment = assignment
            test_result.save()

            assignment.status = 'Completed'
            assignment.save(update_fields=['status'])

            messages.success(
                request,
                'Laboratory test result saved successfully!'
            )

            return redirect('assignment_list')

    else:
        form = LabTestResultForm(instance=result)

    return render(
        request,
        'labtests/add_test_result.html',
        {
            'form': form,
            'assignment': assignment
        }
    )

# Create Patient Laboratory Bill
def create_billing(request):

    if request.method == 'POST':

        form = LabTestBillingForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Patient bill created successfully!'
            )

            return redirect('create_billing')

    else:
        form = LabTestBillingForm()

    return render(
        request,
        'labtests/create_billing.html',
        {'form': form}
    )

# View All Patient Bills
def billing_list(request):

    bills = LabTestBilling.objects.select_related(
        'assignment__patient',
        'assignment__lab_test'
    ).order_by('-bill_date')

    total_bills = bills.count()

    total_amount = sum(
        bill.amount for bill in bills
    )

    paid_bills = bills.filter(
        payment_status='Paid'
    ).count()

    pending_bills = bills.filter(
        payment_status='Pending'
    ).count()

    context = {
        'bills': bills,
        'total_bills': total_bills,
        'total_amount': total_amount,
        'paid_bills': paid_bills,
        'pending_bills': pending_bills,
    }

    return render(
        request,
        'labtests/billing_list.html',
        context
    )


def update_payment_status(request, id):
    bill = get_object_or_404(LabTestBilling, id=id)

    if request.method == 'POST':
        bill.payment_status = 'Paid'
        if not bill.payment_method:
            bill.payment_method = 'Cash'

        bill.save()

        messages.success(request, 'Payment status updated successfully!')

    return redirect('billing_list')