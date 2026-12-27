from django import forms
from .models import LabTest, PatientTestAssignment, LabTestResult


# Laboratory Test Registration Form
class LabTestForm(forms.ModelForm):

    class Meta:
        model = LabTest
        fields = [
            'test_id',
            'test_name',
            'category',
            'price',
            'description'
        ]

        widgets = {
            'test_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Test ID'
            }),
            'test_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Test Name'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Test Price'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Test Description',
                'rows': 3
            }),
        }


# Patient Test Assignment Form
class PatientTestAssignmentForm(forms.ModelForm):

    class Meta:
        model = PatientTestAssignment
        fields = ['patient', 'lab_test', 'notes']

        widgets = {
            'patient': forms.Select(attrs={
                'class': 'form-control'
            }),
            'lab_test': forms.Select(attrs={
                'class': 'form-control'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter additional notes',
                'rows': 4
            }),
        }


# Laboratory Test Result Form
class LabTestResultForm(forms.ModelForm):

    class Meta:
        model = LabTestResult

        fields = [
            'result_value',
            'unit',
            'reference_range',
            'remarks'
        ]

        widgets = {
            'result_value': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Test Result'
            }),
            'unit': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: mg/dL'
            }),
            'reference_range': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Reference Range'
            }),
            'remarks': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Remarks',
                'rows': 4
            }),
        }

from .models import LabTestBilling


class LabTestBillingForm(forms.ModelForm):

    class Meta:
        model = LabTestBilling

        fields = [
            'assignment',
            'amount',
            'payment_status',
            'payment_method'
        ]

        widgets = {
            'assignment': forms.Select(attrs={
                'class': 'form-control'
            }),

            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Amount'
            }),

            'payment_status': forms.Select(attrs={
                'class': 'form-control'
            }),

            'payment_method': forms.Select(attrs={
                'class': 'form-control'
            }),
        }