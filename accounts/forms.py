from django import forms
from .models import Profile
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your first name'
        })
    )

    last_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your last name'
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your email address'
        })
    )

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'email',
            'username',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Choose a username'
        })

        self.fields['password1'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Create a password'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Confirm your password'
        })


class LoginForm(AuthenticationForm):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your username',
            'autocomplete': 'username'
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your password',
            'autocomplete': 'current-password'
        })
    )

class ProfileForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = [
            'profile_image',
            'headline',
            'about',
            'phone',
            'education',
            'experience',
            'skills',
            'linkedin_url',
            'github_url',
            'resume',
        ]

        widgets = {

            'profile_image': forms.ClearableFileInput(attrs={
                'class': 'profile-input',
                'accept': 'image/*'
            }),

            'headline': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Python Full Stack Developer'
            }),

            'about': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Write about yourself...'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter phone number'
            }),

            'education': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Enter your education details'
            }),

            'experience': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Enter internship or work experience'
            }),

            'skills': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 3,
                'placeholder': 'Python, Django, MySQL, HTML, CSS'
            }),

            'linkedin_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://linkedin.com/in/username'
            }),

            'github_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://github.com/username'
            }),

            'resume': forms.ClearableFileInput(attrs={
                'class': 'form-input',
                'accept': '.pdf'
            }),
        }
