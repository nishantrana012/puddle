from django import forms

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

INPUT_CLASSES = 'w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-green-500'

class LoginForm(AuthenticationForm):
    username = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Username'}))
    
    password = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Password'}))

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    username = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Username'}))

    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Email'}))

    password1 = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Password'}))

    password2 = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Confirm Password'}))