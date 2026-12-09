from django.db import models
from django.contrib.auth.models import User


class RoommateProfile(models.Model):

    LIFESTYLE_CHOICES = [
        ('Early riser', 'Early riser'),
        ('Night owl', 'Night owl'),
        ('Flexible', 'Flexible'),
    ]

    STUDY_HABITS_CHOICES = [
        ('At home', 'At home'),
        ('At library', 'At library'),
        ('Group study', 'Group study'),
    ]

    CLEANLINESS_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    LIVING_ENVIRONMENT_CHOICES = [
        ('Quiet', 'Quiet'),
        ('Moderate', 'Moderate'),
        ('Social', 'Social'),
    ]

    student = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='roommate_profile'
    )

    lifestyle = models.CharField(
        max_length=20,
        choices=LIFESTYLE_CHOICES
    )

    study_habits = models.CharField(
        max_length=20,
        choices=STUDY_HABITS_CHOICES
    )

    cleanliness = models.CharField(
        max_length=10,
        choices=CLEANLINESS_CHOICES
    )

    preferred_living_environment = models.CharField(
        max_length=20,
        choices=LIVING_ENVIRONMENT_CHOICES
    )

    def __str__(self):
        return f"{self.student.username} - Roommate Profile"