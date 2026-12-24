
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Certificate
from .forms import CertificateForm


@login_required
def certificate_list(request):

    certificates = Certificate.objects.filter(
        user=request.user
    )

    return render(
        request,
        'certificates/certificate_list.html',
        {'certificates': certificates}
    )


@login_required
def certificate_upload(request):

    if request.method == 'POST':

        form = CertificateForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            certificate = form.save(commit=False)

            certificate.user = request.user

            certificate.save()

            messages.success(
                request,
                'Certificate uploaded successfully!'
            )

            return redirect('certificate_list')

    else:

        form = CertificateForm()

    return render(
        request,
        'certificates/certificate_form.html',
        {
            'form': form,
            'page_title': 'Upload Certificate',
            'button_text': 'Upload Certificate'
        }
    )


@login_required
def certificate_detail(request, pk):

    certificate = get_object_or_404(
        Certificate,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'certificates/certificate_detail.html',
        {'certificate': certificate}
    )


@login_required
def certificate_edit(request, pk):

    certificate = get_object_or_404(
        Certificate,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = CertificateForm(
            request.POST,
            request.FILES,
            instance=certificate
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Certificate updated successfully!'
            )

            return redirect(
                'certificate_detail',
                pk=certificate.pk
            )

    else:

        form = CertificateForm(instance=certificate)

    return render(
        request,
        'certificates/certificate_form.html',
        {
            'form': form,
            'page_title': 'Edit Certificate',
            'button_text': 'Update Certificate'
        }
    )


@login_required
def certificate_delete(request, pk):

    certificate = get_object_or_404(
        Certificate,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        certificate.delete()

        messages.success(
            request,
            'Certificate deleted successfully!'
        )

        return redirect('certificate_list')

    return render(
        request,
        'certificates/certificate_delete.html',
        {'certificate': certificate}
    )

