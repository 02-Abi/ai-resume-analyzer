from django.urls import path
from .views import JobRecommendationView

urlpatterns = [
    path('recommend/', JobRecommendationView.as_view()),
    path('create/', JobCreateView.as_view()),
    path('analytics/', AnalyticsView.as_view()),


]
