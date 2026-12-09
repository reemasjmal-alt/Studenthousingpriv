from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )
    full_name = models.CharField(max_length=150)
    university_id = models.CharField(max_length=50, unique=True)
    major = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=30, blank=True, null=True)

    def __str__(self):
        return self.full_name


class PasswordReuseCheck(models.Model):
    fingerprint = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return "Password fingerprint"