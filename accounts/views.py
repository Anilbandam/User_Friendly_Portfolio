from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from .forms import ProfileForm
from certificates.models import Certificate
from projects.models import Project
from .forms import RegisterForm, LoginForm
from .resume_parser import extract_resume_text, parse_resume


def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            # Automatically login after registration
            login(request, user)

            messages.success(
                request,
                'Account created successfully!'
            )

            return redirect('dashboard')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = LoginForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('dashboard')

    else:
        form = LoginForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )








@login_required
def dashboard_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('dashboard')

    else:

        form = ProfileForm(instance=profile)

    certificates = Certificate.objects.filter(
        user=request.user
    )

    projects = Project.objects.filter(
        user=request.user
    )

    context = {
        'profile': profile,
        'form': form,
        'certificates': certificates,
        'projects': projects,
        'certificate_count': certificates.count(),
        'project_count': projects.count(),
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )
def logout_view(request):
    logout(request)
    messages.success(request, "You have successfully logged out.")
    return redirect('login')

@login_required
def resume_upload_view(request):

    if request.method == "POST":

        uploaded_file = request.FILES.get("resume")

        if not uploaded_file:
            messages.error(request, "Please select your resume.")
            return redirect("dashboard")

        allowed_extensions = [".pdf", ".docx", ".txt"]

        import os
        extension = os.path.splitext(uploaded_file.name)[1].lower()

        if extension not in allowed_extensions:
            messages.error(
                request,
                "Only PDF, DOCX and TXT files are supported."
            )
            return redirect("dashboard")

        if uploaded_file.size > 5 * 1024 * 1024:
            messages.error(
                request,
                "Resume size must be below 5 MB."
            )
            return redirect("dashboard")

        try:
            text = extract_resume_text(uploaded_file)
            extracted_data = parse_resume(text)

            if not extracted_data:
                messages.warning(
                    request,
                    "No supported details were detected. "
                    "Please use a text-based resume."
                )
                return redirect("dashboard")

            profile, created = Profile.objects.get_or_create(
                user=request.user
            )

            # Save uploaded resume
            profile.resume = uploaded_file

            # Fill only details detected in the resume.
            fields = [
                "phone",
                "skills",
                "education",
                "experience",
                "about",
                "linkedin_url",
                "github_url",
            ]

            for field in fields:
                if extracted_data.get(field):
                    setattr(profile, field, extracted_data[field])

            profile.save()

            messages.success(
                request,
                "Resume uploaded! Detected details have been "
                "filled into your profile. Please review and save them."
            )

        except Exception as error:
            messages.error(
                request,
                "Could not read this resume. Please check the file "
                "and try again."
            )

    return redirect("dashboard")
