from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_labtest, name='register_labtest'),

    path('list/', views.labtest_list, name='labtest_list'),

    path('edit/<int:id>/', views.edit_labtest, name='edit_labtest'),

    path('delete/<int:id>/', views.delete_labtest, name='delete_labtest'),

    path('dashboard/', views.labtest_dashboard, name='labtest_dashboard'),

    path('assignments/', views.assignment_list, name='assignment_list'),

    path('billing/create/', views.create_billing, name='create_billing'),

    path('billing/list/', views.billing_list, name='billing_list'),

    path('billing/update-payment/<int:id>/', views.update_payment_status, name='update_payment_status'),
    path(
        'assignments/update/<int:id>/',
        views.update_assignment_status,
        name='update_assignment_status'
    ),

    path('assign-test/', views.assign_test, name='assign_test'),

    path(
        'results/add/<int:assignment_id>/',
        views.add_test_result,
        name='add_test_result'
    ),
]