from django.db import models
from accounts.models import User, Skill

class JobPost(models.Model):
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='job_posts')
    title = models.CharField(max_length=200)
    description = models.TextField()
    skills = models.ManyToManyField(Skill, related_name='jobs')
    stipend = models.CharField(max_length=100, blank=True, null=True)
    deadline = models.DateField()
    location = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
