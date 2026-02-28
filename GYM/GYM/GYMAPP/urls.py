from django.urls import path
from . import views
from GYMAPP.views import add_trainer

urlpatterns = [
    path('', views.home, name='home'),

    #trainer info

    path('add_trainer/', add_trainer , name='add_trainer_url'),
    
    # Member URLs
    path('members/', views.member_list, name='member_list'),
    path('members/new/', views.member_create, name='member_create'),
    path('members/<int:pk>/edit/', views.member_update, name='member_update'),
    path('members/<int:pk>/delete/', views.member_delete, name='member_delete'),
    
    # Payment URLs
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/new/', views.payment_create, name='payment_create'),
    path('payments/<int:pk>/delete/', views.payment_delete, name='payment_delete'),
    
    # Attendance URLs
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/new/', views.attendance_create, name='attendance_create'),
    path('attendance/<int:pk>/checkout/', views.attendance_checkout, name='attendance_checkout'),
    path('attendance/<int:pk>/delete/', views.attendance_delete, name='attendance_delete'),
]