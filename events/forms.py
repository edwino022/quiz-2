from django import forms
from django.core.exceptions import ValidationError
from .models import EventRegistration

class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = '__all__'

    def clean_full_name(self):
        name = self.cleaned_data['full_name']
        if len(name) < 5:
            raise ValidationError("Full name must be at least 5 characters.")
        return name

    def clean_email(self):
        email = self.cleaned_data['email']
        if not email.endswith('@gmail.com'):
            raise ValidationError("Email must end with @gmail.com")
        return email

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 18:
            raise ValidationError("Age must be 18 and above.")
        return age

    def clean_password(self):
        password = self.cleaned_data['password']
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters.")
        return password