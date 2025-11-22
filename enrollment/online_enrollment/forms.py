from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Student, Address, Education, Family, Subject

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your username',
        })
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter your password',
        })
    )

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'example@gmail.com'
        })
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Create a strong password'
        })
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Re-enter your password'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Create your username'
            }),
        }
        help_texts = {
            'username': None,
            'email': None,
            'password': None,
            'password2': None,
        }

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'lrn', 'student_id', 'gender']

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['street', 'baranggay', 'city', 'province', 'zip_code']

class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['elementary', 'highschool', 'tertiary', 'achievements', 'year']

class FamilyForm(forms.ModelForm):
    class Meta:
        model = Family
        fields = ['mother_name', 'mother_contact', 'father_name', 'father_contact', 'guardian']

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['subject_code', 'subject_name', 'time', 'room', 'units']