
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator


class Project(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='projects'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    technologies = models.CharField(
        max_length=300,
        help_text="Example: Python, Django, MySQL, HTML, CSS"
    )

    github_url = models.URLField(
        blank=True,
        null=True
    )

    live_url = models.URLField(
        blank=True,
        null=True
    )

    project_image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            )
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

