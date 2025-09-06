from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Resume


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = [
            'title', 'full_name', 'email', 'phone', 'address',
            'objective', 'education', 'experience', 'skills',
            'projects', 'certifications', 'template'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'objective': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'education': forms.Textarea(attrs={
                'rows': 5,
                'class': 'form-control',
                'placeholder': 'Degree|Institution|Year|Description (each entry on a new line)'
            }),
            'experience': forms.Textarea(attrs={
                'rows': 5,
                'class': 'form-control',
                'placeholder': 'Job Title|Company|Duration|Description (each entry on a new line)'
            }),
            'skills': forms.Textarea(attrs={
                'rows': 3,
                'class': 'form-control',
                'placeholder': 'Comma separated list of skills'
            }),
            'projects': forms.Textarea(attrs={
                'rows': 5,
                'class': 'form-control',
                'placeholder': 'Project Name|Technologies|Description (each entry on a new line)'
            }),
            'certifications': forms.Textarea(attrs={
                'rows': 3,
                'class': 'form-control',
                'placeholder': 'Certification|Issuer|Year (each entry on a new line)'
            }),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'template': forms.Select(attrs={'class': 'form-control'}),
        }