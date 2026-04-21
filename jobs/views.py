from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JobPost
from accounts.models import Skill
from django.db.models import Q

def job_list_view(request):
    jobs = JobPost.objects.all().order_by('-created_at')
    skills = Skill.objects.all()
    
    # Filter by skill
    skill_filter = request.GET.get('skill')
    if skill_filter:
        jobs = jobs.filter(skills__name=skill_filter)
        
    return render(request, 'jobs/list.html', {
        'jobs': jobs,
        'skills': skills,
        'current_skill': skill_filter
    })

def job_detail_view(request, job_id):
    job = get_object_or_404(JobPost, id=job_id)
    # Check if student has already applied
    has_applied = False
    if request.user.is_authenticated and request.user.role == 'student':
        has_applied = job.applications.filter(student=request.user).exists()
        
    return render(request, 'jobs/detail.html', {
        'job': job,
        'has_applied': has_applied
    })

@login_required
def job_create_view(request):
    if request.user.role != 'recruiter':
        return redirect('accounts:home')
        
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        stipend = request.POST.get('stipend')
        deadline = request.POST.get('deadline')
        location = request.POST.get('location')
        skill_names = request.POST.get('skills', '').split(',')
        
        job = JobPost.objects.create(
            recruiter=request.user,
            title=title,
            description=description,
            stipend=stipend,
            deadline=deadline,
            location=location
        )
        
        # Process skills
        for skill_name in skill_names:
            skill_name = skill_name.strip()
            if skill_name:
                skill, _ = Skill.objects.get_or_create(name=skill_name.lower())
                job.skills.add(skill)
                
        return redirect('applications:recruiter_dashboard')
        
    return render(request, 'jobs/create.html')
