from django.urls import path
from . import views

urlpatterns = [
    path('appointments/', views.get_appointments, name='get_appointments'),
    path('appointments/book/', views.book_appointment, name='book_appointment'),
    path('appointments/<int:pk>/status/', views.update_appointment_status, name='update_status'),
]
