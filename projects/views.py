
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Project
from .forms import ProjectForm


@login_required
def project_list(request):

    projects = Project.objects.filter(
        user=request.user
    )

    return render(
        request,
        'projects/project_list.html',
        {'projects': projects}
    )


@login_required
def project_upload(request):

    if request.method == 'POST':

        form = ProjectForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            project = form.save(commit=False)

            project.user = request.user

            project.save()

            messages.success(
                request,
                'Project added successfully!'
            )

            return redirect('project_list')

    else:

        form = ProjectForm()

    return render(
        request,
        'projects/project_form.html',
        {
            'form': form,
            'page_title': 'Add New Project',
            'button_text': 'Add Project'
        }
    )


@login_required
def project_detail(request, pk):

    project = get_object_or_404(
        Project,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'projects/project_detail.html',
        {'project': project}
    )


@login_required
def project_edit(request, pk):

    project = get_object_or_404(
        Project,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = ProjectForm(
            request.POST,
            request.FILES,
            instance=project
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Project updated successfully!'
            )

            return redirect(
                'project_detail',
                pk=project.pk
            )

    else:

        form = ProjectForm(instance=project)

    return render(
        request,
        'projects/project_form.html',
        {
            'form': form,
            'page_title': 'Edit Project',
            'button_text': 'Update Project'
        }
    )


@login_required
def project_delete(request, pk):

    project = get_object_or_404(
        Project,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        project.delete()

        messages.success(
            request,
            'Project deleted successfully!'
        )

        return redirect('project_list')

    return render(
        request,
        'projects/project_delete.html',
        {'project': project}
    )
