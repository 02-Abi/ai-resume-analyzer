from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Resume
from .serializers import ResumeSerializer
from ml_engine.resume_parser import extract_text
from ml_engine.skill_extractor import extract_skills

class ResumeUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        resume = Resume.objects.create(
            user=request.user,
            file=request.FILES['file']
        )

        file_path = resume.file.path
        text = extract_text(file_path)
        skills = extract_skills(text)

        resume.extracted_text = text
        resume.skills = skills
        resume.save()

        return Response({
            "message": "Resume analyzed successfully",
            "skills": skills
        })

