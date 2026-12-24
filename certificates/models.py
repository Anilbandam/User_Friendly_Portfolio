

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator


class Certificate(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='certificates'
    )

    title = models.CharField(max_length=200)

    issuer = models.CharField(max_length=200)

    issue_date = models.DateField()

    description = models.TextField(
        blank=True,
        null=True
    )

    certificate_id = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    credential_url = models.URLField(
        blank=True,
        null=True
    )

    certificate_file = models.FileField(
        upload_to='certificates/',
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf', 'jpg', 'jpeg', 'png']
            )
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

