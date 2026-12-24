from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'issuer',
        'user',
        'issue_date',
        'created_at'
    )

    search_fields = (
        'title',
        'issuer',
        'user__username'
    )

    list_filter = (
        'issue_date',
        'created_at'
    )