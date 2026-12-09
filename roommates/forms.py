
from django import forms
from .models import RoommateProfile


class RoommateProfileForm(forms.ModelForm):

    class Meta:
        model = RoommateProfile

        fields = [
            'lifestyle',
            'study_habits',
            'cleanliness',
            'preferred_living_environment',
        ]

        labels = {
            'lifestyle': 'Lifestyle',
            'study_habits': 'Study Habits',
            'cleanliness': 'Cleanliness',
            'preferred_living_environment': 'Preferred Living Environment',
        }

        widgets = {
            'lifestyle': forms.Select(),
            'study_habits': forms.Select(),
            'cleanliness': forms.Select(),
            'preferred_living_environment': forms.Select(),
        }
