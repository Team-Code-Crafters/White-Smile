from django.urls import path
from . import views

urlpatterns = [
    # Frontend
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('whiteteeth/', views.whiteteeth, name='whiteteeth'),
    path('braces/', views.braces, name='braces'),
    path('dentalimplants/', views.dental_implants, name='dentalimplants'),
    path('rootcanal/', views.rootcanal, name='rootcanal'),
    path('cosmetic/', views.cosmetic, name='cosmetic'),
    path('tips/', views.tips, name='tips'),
    path('nutrition/', views.nutrition, name='nutrition'),

    # Appointment
    path('appointment/', views.book_appointment, name='book_appointment'),

    # Admin
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('update-status/<int:booking_id>/<str:status>/', views.update_status, name='update_status'),
]
