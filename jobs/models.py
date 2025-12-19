from django.db import models

# Create your models here.
class Job(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    skills_required = models.JSONField()
    def __str__(self):
        return self.title
