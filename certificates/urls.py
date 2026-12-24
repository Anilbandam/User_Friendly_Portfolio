
from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.certificate_list,
        name='certificate_list'
    ),

    path(
        'upload/',
        views.certificate_upload,
        name='certificate_upload'
    ),

    path(
        'detail/<int:pk>/',
        views.certificate_detail,
        name='certificate_detail'
    ),

    path(
        'edit/<int:pk>/',
        views.certificate_edit,
        name='certificate_edit'
    ),

    path(
        'delete/<int:pk>/',
        views.certificate_delete,
        name='certificate_delete'
    ),

]
