from django.urls import path, include
from rest_framework import routers
from .views import ContentAnalysisViewSet, EngagementPredictionViewSet, TimeSeriesAnalysisViewSet

router = routers.DefaultRouter()
router.register(r'content-analysis', ContentAnalysisViewSet, basename='content-analysis')
router.register(r'predictions', EngagementPredictionViewSet, basename='predictions')
router.register(r'time-series', TimeSeriesAnalysisViewSet, basename='time-series')

urlpatterns = [
    path('', include(router.urls)),
]
