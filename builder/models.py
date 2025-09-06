from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Resume(models.Model):
    TEMPLATE_CHOICES = [
        ('template1', 'Professional Blue'),
        ('template2', 'Modern Red'),
        ('template3', 'Classic Green'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    objective = models.TextField()

    # Education
    education = models.TextField(help_text="Format: Degree|Institution|Year|Description (each entry on a new line)")

    # Experience
    experience = models.TextField(help_text="Format: Job Title|Company|Duration|Description (each entry on a new line)")

    # Skills
    skills = models.TextField(help_text="Comma separated list of skills")

    # Projects
    projects = models.TextField(help_text="Format: Project Name|Technologies|Description (each entry on a new line)")

    # Certifications
    certifications = models.TextField(blank=True,
                                      help_text="Format: Certification|Issuer|Year (each entry on a new line)")

    # Template
    template = models.CharField(max_length=20, choices=TEMPLATE_CHOICES, default='template1')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('resume_preview', kwargs={'pk': self.pk})

    def get_education_list(self):
        if not self.education:
            return []
        entries = self.education.strip().split('\n')
        result = []
        for entry in entries:
            parts = entry.split('|')
            if len(parts) >= 4:
                result.append({
                    'degree': parts[0],
                    'institution': parts[1],
                    'year': parts[2],
                    'description': parts[3]
                })
        return result

    def get_experience_list(self):
        if not self.experience:
            return []
        entries = self.experience.strip().split('\n')
        result = []
        for entry in entries:
            parts = entry.split('|')
            if len(parts) >= 4:
                result.append({
                    'job_title': parts[0],
                    'company': parts[1],
                    'duration': parts[2],
                    'description': parts[3]
                })
        return result

    def get_projects_list(self):
        if not self.projects:
            return []
        entries = self.projects.strip().split('\n')
        result = []
        for entry in entries:
            parts = entry.split('|')
            if len(parts) >= 3:
                result.append({
                    'name': parts[0],
                    'technologies': parts[1],
                    'description': parts[2]
                })
        return result

    def get_certifications_list(self):
        if not self.certifications:
            return []
        entries = self.certifications.strip().split('\n')
        result = []
        for entry in entries:
            parts = entry.split('|')
            if len(parts) >= 3:
                result.append({
                    'name': parts[0],
                    'issuer': parts[1],
                    'year': parts[2]
                })
        return result

    def get_skills_list(self):
        if not self.skills:
            return []
        return [skill.strip() for skill in self.skills.split(',')]