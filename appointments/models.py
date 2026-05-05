from django.db import models

class User(models.Model):
    ROLE_CHOICES = [('resident', 'Resident'), ('staff', 'Staff')]
    name     = models.CharField(max_length=100)
    email    = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    role     = models.CharField(max_length=10, choices=ROLE_CHOICES, default='resident')

    def __str__(self):
        return self.name

class TimeSlot(models.Model):
    date         = models.DateField()
    time         = models.CharField(max_length=20)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.date} {self.time}'

class Appointment(models.Model):
    STATUS_CHOICES = [('pending','Pending'),('approved','Approved'),('cancelled','Cancelled')]
    resident     = models.ForeignKey(User, on_delete=models.CASCADE)
    service_type = models.CharField(max_length=200)
    date         = models.DateField()
    time_slot    = models.CharField(max_length=20)
    status       = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.resident} - {self.service_type} ({self.status})'
