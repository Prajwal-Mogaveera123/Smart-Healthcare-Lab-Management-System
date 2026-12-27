
from django.contrib import admin
from .models import LabTest, PatientTestAssignment, LabTestResult, LabTestBilling


@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = (
        'test_id',
        'test_name',
        'category',
        'price',
        'created_date'
    )
    search_fields = ('test_id', 'test_name')
    list_filter = ('category', 'created_date')


@admin.register(PatientTestAssignment)
class PatientTestAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'patient',
        'lab_test',
        'assigned_date',
        'status'
    )
    search_fields = (
        'patient__full_name',
        'patient__patient_id',
        'lab_test__test_name'
    )
    list_filter = ('status', 'assigned_date')


@admin.register(LabTestResult)
class LabTestResultAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'assignment',
        'result_value',
        'unit',
        'result_date'
    )
    search_fields = (
        'assignment__patient__full_name',
        'assignment__lab_test__test_name'
    )
    list_filter = ('result_date',)


@admin.register(LabTestBilling)
class LabTestBillingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'assignment',
        'amount',
        'payment_status',
        'payment_method',
        'bill_date'
    )
    search_fields = (
        'assignment__patient__full_name',
        'assignment__patient__patient_id'
    )
    list_filter = ('payment_status', 'payment_method', 'bill_date')
