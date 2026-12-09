
from django import forms
from .models import HousingListing


class HousingListingForm(forms.ModelForm):

    class Meta:
        model = HousingListing

        fields = [
            'location',
            'price',
            'number_of_occupants',
            'details',
            'lifestyle',
            'study_habits',
            'cleanliness',
            'preferred_living_environment',
        ]

        labels = {
            'location': 'Neighborhood',
            'price': 'Monthly Budget (SAR)',
            'number_of_occupants': 'Number of Occupants',
            'details': 'Housing Details',
            'lifestyle': 'Lifestyle Preference',
            'study_habits': 'Study Habits',
            'cleanliness': 'Cleanliness Level',
            'preferred_living_environment': 'Preferred Living Environment',
        }

        widgets = {
            'location': forms.TextInput(
                attrs={'placeholder': 'Enter neighborhood'}
            ),
            'price': forms.NumberInput(
                attrs={'placeholder': 'Enter price', 'step': '0.01', 'lang': 'en'}
            ),
            'number_of_occupants': forms.NumberInput(
                attrs={'min': '1', 'max': '10', 'step': '1', 'lang': 'en'}
            ),
            'details': forms.Textarea(
                attrs={'rows': 4, 'placeholder': 'Describe the housing'}
            ),
        }

    def clean_number_of_occupants(self):
        occupants = self.cleaned_data['number_of_occupants']

        if occupants < 1 or occupants > 10:
            raise forms.ValidationError(
                'Number of occupants must be between 1 and 10.'
            )

        return occupants
