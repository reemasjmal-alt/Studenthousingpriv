
from django.db import models
from django.contrib.auth.models import User


class HousingListing(models.Model):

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

    added_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='housing_listings'
    )

    location = models.CharField(max_length=150, db_index=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_index=True
    )

    number_of_occupants = models.PositiveIntegerField()

    details = models.TextField()

    lifestyle = models.CharField(
        max_length=20,
        choices=LIFESTYLE_CHOICES,
        null=True,
        blank=True
    )

    study_habits = models.CharField(
        max_length=20,
        choices=STUDY_HABITS_CHOICES,
        null=True,
        blank=True
    )

    cleanliness = models.CharField(
        max_length=10,
        choices=CLEANLINESS_CHOICES,
        null=True,
        blank=True
    )

    preferred_living_environment = models.CharField(
        max_length=20,
        choices=LIVING_ENVIRONMENT_CHOICES,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.location} - {self.price}"
