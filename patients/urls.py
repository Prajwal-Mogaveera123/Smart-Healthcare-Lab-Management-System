
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_patient, name='register_patient'),
    path('list/', views.patient_list, name='patient_list'),
    path('details/<int:id>/', views.patient_details, name='patient_details'),
    path('edit/<int:id>/', views.edit_patient, name='edit_patient'),
    path('delete/<int:id>/', views.delete_patient, name='delete_patient'),
    path('dashboard/', views.dashboard, name='dashboard'),
    

    path(
        'test-history/<int:id>/',
        views.patient_test_history,
        name='patient_test_history'
    ),

    path(
        'lab-report/<int:id>/',
        views.patient_lab_report,
        name='patient_lab_report'
    ),
]
