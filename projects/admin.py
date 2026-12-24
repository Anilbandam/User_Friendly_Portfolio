
from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'user',
        'technologies',
        'created_at'
    )

    search_fields = (
        'title',
        'technologies',
        'user__username'
    )

    list_filter = (
        'created_at',
    )

