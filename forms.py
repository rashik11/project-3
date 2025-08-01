from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    rgb_pattern = forms.CharField(required=True, widget=forms.HiddenInput())
    image_sequence = forms.CharField(required=True, widget=forms.HiddenInput())

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'rgb_pattern', 'image_sequence')

class FirstFactorAuthenticationForm(AuthenticationForm):
    pass

class SecondFactorForm(forms.Form):
    rgb_pattern = forms.CharField(required=True, widget=forms.HiddenInput())
    image_sequence = forms.CharField(required=True, widget=forms.HiddenInput())
