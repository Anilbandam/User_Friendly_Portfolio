
from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    profile_image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    headline = models.CharField(
        max_length=200,
        default='Python Full Stack Developer'
    )

    about = models.TextField(blank=True)

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    education = models.TextField(blank=True)

    experience = models.TextField(blank=True)

    skills = models.TextField(blank=True)

    linkedin_url = models.URLField(blank=True)

    github_url = models.URLField(blank=True)

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username

