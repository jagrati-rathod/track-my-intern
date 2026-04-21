from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.models import Skill

@login_required
def profile_view(request):
    if request.user.role != 'student':
        return redirect('accounts:home')
        
    profile = request.user.student_profile
    
    if request.method == 'POST':
        college = request.POST.get('college')
        grad_year = request.POST.get('graduation_year')
        skill_names = request.POST.get('skills', '').split(',')
        resume_file = request.FILES.get('resume')
        
        # Update profile
        if college: profile.college = college
        if grad_year: profile.graduation_year = int(grad_year)
        if resume_file: profile.resume = resume_file
        
        profile.save()
        
        # Process skills
        profile.skills.clear()
        for skill_name in skill_names:
            skill_name = skill_name.strip()
            if skill_name:
                skill, _ = Skill.objects.get_or_create(name=skill_name.lower())
                profile.skills.add(skill)
                
        messages.success(request, "Profile updated successfully!")
        return redirect('resume:profile')
        
    # Get current skills as comma separated string
    current_skills = ', '.join([s.name for s in profile.skills.all()])
    
    return render(request, 'accounts/profile.html', {
        'profile': profile,
        'current_skills': current_skills
    })
