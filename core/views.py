from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm, ResumeUploadForm, JobForm
from .models import Job, Resume, Application

# -------------------------
# Home / Root view
# -------------------------
def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'core/home.html')


# -------------------------
# User Registration
# -------------------------
def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Set user_type in profile
            if hasattr(user, 'profile'):
                user.profile.user_type = form.cleaned_data['user_type']
                user.profile.save()

            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'core/register.html', {'form': form})


# -------------------------
# Dashboard
# -------------------------
@login_required
def dashboard(request):
    # Safe access to profile
    user_type = getattr(request.user, 'profile', None)
    if not user_type:
        return redirect('register')  # fallback if profile missing

    if request.user.profile.user_type == 'employer':
        jobs = Job.objects.filter(employer=request.user)
        return render(request, 'core/employer_dashboard.html', {'jobs': jobs})
    else:
        jobs = Job.objects.all()
        return render(request, 'core/jobseeker_dashboard.html', {'jobs': jobs})


# -------------------------
# Upload Resume
# -------------------------
@login_required
def upload_resume(request):
    if request.user.profile.user_type != 'jobseeker':
        return redirect('dashboard')  # only job seekers can upload resume

    if request.method == "POST":
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.job_seeker = request.user
            resume.save()
            return redirect('dashboard')
    else:
        form = ResumeUploadForm()
    return render(request, 'core/upload_resume.html', {'form': form})


# -------------------------
# Post Job (Employer)
# -------------------------
@login_required
def post_job(request):
    if request.user.profile.user_type != 'employer':
        return redirect('dashboard')  # only employers can post jobs

    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            return redirect('dashboard')
    else:
        form = JobForm()
    return render(request, 'core/post_job.html', {'form': form})


# -------------------------
# Apply for Job (Job Seeker)
# -------------------------
@login_required
def apply_job(request, job_id):
    if request.user.profile.user_type != 'jobseeker':
        return redirect('dashboard')  # only job seekers can apply

    job = get_object_or_404(Job, id=job_id)
    resume = Resume.objects.filter(job_seeker=request.user).last()

    if resume is None:
        return redirect('upload_resume')  # prompt to upload resume first

    # Prevent duplicate applications
    if not Application.objects.filter(job=job, job_seeker=request.user).exists():
        Application.objects.create(job=job, job_seeker=request.user, resume=resume)

    return redirect('dashboard')


# -------------------------
# Shortlist Candidate (Employer)
# -------------------------
@login_required
def shortlist(request, app_id):
    app = get_object_or_404(Application, id=app_id)

    if request.user != app.job.employer:
        return redirect('dashboard')  # only the employer who posted the job can shortlist

    app.status = 'shortlisted'
    app.save()
    return redirect('dashboard')


# -------------------------
# Schedule Interview (Employer)
# -------------------------
@login_required
def schedule_interview(request, app_id):
    app = get_object_or_404(Application, id=app_id)

    if request.user != app.job.employer:
        return redirect('dashboard')  # only employer can schedule

    if request.method == "POST":
        date = request.POST.get('interview_date')
        if date:
            app.status = 'interview'
            app.interview_date = date
            app.save()
            return redirect('dashboard')

    return render(request, 'core/schedule_interview.html', {'app': app})
