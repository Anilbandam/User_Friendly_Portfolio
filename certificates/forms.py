
from django import forms
from .models import Certificate


class CertificateForm(forms.ModelForm):

    class Meta:
        model = Certificate

        fields = [
            'title',
            'issuer',
            'issue_date',
            'description',
            'certificate_id',
            'credential_url',
            'certificate_file',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter certificate name'
            }),

            'issuer': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter issuing organization'
            }),

            'issue_date': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Enter certificate description',
                'rows': 4
            }),

            'certificate_id': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter certificate ID'
            }),

            'credential_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://example.com/verify'
            }),

            'certificate_file': forms.ClearableFileInput(attrs={
                'class': 'form-input',
                'accept': '.pdf,.jpg,.jpeg,.png'
            }),
        }

    def clean_certificate_file(self):

        file = self.cleaned_data.get('certificate_file')

        if file and file.size > 10 * 1024 * 1024:
            raise forms.ValidationError(
                'File size must not exceed 10 MB.'
            )

        return file
