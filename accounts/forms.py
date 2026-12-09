

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, BaseUserCreationForm
from django.db import transaction
from django.utils.crypto import salted_hmac

from .models import StudentProfile, PasswordReuseCheck


class StudentRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)
    full_name = forms.CharField(max_length=150, required=True)
    university_id = forms.CharField(max_length=50, required=True)
    major = forms.CharField(max_length=100, required=False)
    phone_number = forms.CharField(
    max_length=30,
    required=False,
    label="Phone Number (Optional)"
)
    password1 = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput,
        help_text="Weak passwords are accepted, but using a stronger password is recommended."
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'full_name',
            'university_id',
            'major',
            'phone_number',
            'password1',
            'password2',
        ]

    def _post_clean(self):
        super(BaseUserCreationForm, self)._post_clean()

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if not email.endswith('@iau.edu.sa'):
            raise forms.ValidationError(
                'Please use your university email (@iau.edu.sa).'
            )

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'This email is already registered.'
            )

        return email

    def clean_university_id(self):
        university_id = self.cleaned_data['university_id'].strip()

        if StudentProfile.objects.filter(
            university_id=university_id
        ).exists():
            raise forms.ValidationError(
                'This university ID is already registered.'
            )

        return university_id

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError(
                "The two password fields didn't match."
            )

        if password1:
            fingerprint = salted_hmac(
                'accounts.password_reuse',
                password1,
                algorithm='sha256'
            ).hexdigest()

            if PasswordReuseCheck.objects.filter(
                fingerprint=fingerprint
            ).exists():
                raise forms.ValidationError(
                    'This password has already been used by another user.'
                )

        return password2

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()

            StudentProfile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                university_id=self.cleaned_data['university_id'],
                major=self.cleaned_data['major'],
                phone_number=self.cleaned_data.get('phone_number') or None,
            )

            fingerprint = salted_hmac(
                'accounts.password_reuse',
                self.cleaned_data['password1'],
                algorithm='sha256'
            ).hexdigest()

            PasswordReuseCheck.objects.create(
                fingerprint=fingerprint
            )

        return user


class StudentProfileForm(forms.ModelForm):

    class Meta:
        model = StudentProfile
        fields = [
            'full_name',
            'university_id',
            'major',
            'phone_number',
        ]


