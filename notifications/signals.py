from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from django.core.mail import send_mail
from jobs.models import JobPost
from accounts.models import User
from .models import Notification

@receiver(m2m_changed, sender=JobPost.skills.through)
def notify_students_on_new_job(sender, instance, action, **kwargs):
    if action == 'post_add':
        # Find all students who have any of the skills required for this job
        job_skills = instance.skills.all()
        if not job_skills:
            return
            
        matching_students = User.objects.filter(
            role='student',
            student_profile__skills__in=job_skills
        ).distinct()
        
        for student in matching_students:
            # Create notification
            message = f"A new job '{instance.title}' matching your skills has been posted!"
            Notification.objects.create(user=student, message=message)
            
            # Send email
            if student.email:
                try:
                    send_mail(
                        subject='New Job Matching Your Skills',
                        message=message,
                        from_email='noreply@trackmyintern.com',
                        recipient_list=[student.email],
                        fail_silently=True,
                    )
                except Exception as e:
                    print(f"Failed to send email to {student.email}: {e}")
