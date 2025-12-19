from django.db import models

# Create your models here.
class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField()
    skills = models.JSONField()
    score = models.FloatField(default=0)
