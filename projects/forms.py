
from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):

    class Meta:

        model = Project

        fields = [
            'title',
            'description',
            'technologies',
            'github_url',
            'live_url',
            'project_image',
        ]

        widgets = {

            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter project name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Describe your project...',
                'rows': 5
            }),

            'technologies': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Python, Django, MySQL, HTML, CSS'
            }),

            'github_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://github.com/username/project'
            }),

            'live_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://yourproject.com'
            }),

            'project_image': forms.ClearableFileInput(attrs={
                'class': 'form-input',
                'accept': '.jpg,.jpeg,.png'
            }),
        }

    def clean_project_image(self):

        image = self.cleaned_data.get('project_image')

        if image and image.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                'Image size must be less than 5 MB.'
            )

        return image
