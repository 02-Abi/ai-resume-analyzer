from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Job
from ml_engine.job_matcher import recommend_jobs
from resumes.models import Resume
from rest_framework.permissions import IsAdminUser
from rest_framework.generics import CreateAPIView
from .serializers import JobSerializer
from ml_engine.job_matcher import calculate_resume_score

recommendations = recommend_jobs(resume.extracted_text, jobs)
resume.score = calculate_resume_score(recommendations)
resume.save()

class JobCreateView(CreateAPIView):
    permission_classes = [IsAdminUser]
    serializer_class = JobSerializer

class JobRecommendationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        resume = Resume.objects.filter(user=request.user).last()
        jobs = Job.objects.all()

        recommendations = recommend_jobs(resume.extracted_text, jobs)

        return Response(recommendations)


class AnalyticsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        data = {
            "total_jobs": Job.objects.count(),
            "total_resumes": Resume.objects.count(),
            "top_skills": {}
        }

        for resume in Resume.objects.all():
            for skill in resume.skills:
                data["top_skills"][skill] = data["top_skills"].get(skill, 0) + 1

        return Response(data)
