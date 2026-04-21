from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Application
from jobs.models import JobPost

@login_required
def apply_job_view(request, job_id):
    if request.user.role != 'student':
        messages.error(request, "Only students can apply for jobs.")
        return redirect('jobs:list')
        
    job = get_object_or_404(JobPost, id=job_id)
    
    # Check if a resume is uploaded
    if not hasattr(request.user, 'student_profile') or not request.user.student_profile.resume:
        messages.error(request, "Please upload a resume in your profile before applying.")
        return redirect('resume:profile')
        
    # Check if already applied
    if Application.objects.filter(student=request.user, job=job).exists():
        messages.warning(request, "You have already applied for this job.")
        return redirect('jobs:detail', job_id=job.id)
        
    Application.objects.create(student=request.user, job=job)
    messages.success(request, f"Successfully applied for {job.title}!")
    return redirect('applications:dashboard')

@login_required
def dashboard_view(request):
    if request.user.role != 'student':
        return redirect('accounts:home')
        
    applications = Application.objects.filter(student=request.user).order_by('-applied_at')
    return render(request, 'applications/dashboard.html', {'applications': applications})

@login_required
def recruiter_dashboard_view(request):
    if request.user.role != 'recruiter':
        return redirect('accounts:home')
        
    jobs = request.user.job_posts.all().order_by('-created_at')
    return render(request, 'recruiter/dashboard.html', {'jobs': jobs})

@login_required
def update_status_view(request, app_id):
    if request.user.role != 'recruiter':
        return redirect('accounts:home')
        
    application = get_object_or_404(Application, id=app_id)
    
    # Ensure recruiter owns the job
    if application.job.recruiter != request.user:
        return redirect('accounts:home')
        
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Application.STATUS_CHOICES):
            application.status = new_status
            application.save()
            messages.success(request, f"Application status updated to {new_status}.")
            
    return redirect('applications:recruiter_dashboard')
