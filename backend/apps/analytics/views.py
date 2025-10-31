from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import ContentAnalysis, EngagementPrediction, TimeSeriesAnalysis
from .serializers import ContentAnalysisSerializer, EngagementPredictionSerializer, TimeSeriesAnalysisSerializer

class ContentAnalysisViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    queryset = ContentAnalysis.objects.all()
    serializer_class = ContentAnalysisSerializer

    def get_queryset(self):
        return ContentAnalysis.objects.filter(post__user=self.request.user)

class EngagementPredictionViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    queryset = EngagementPrediction.objects.all()
    serializer_class = EngagementPredictionSerializer

    def get_queryset(self):
        return EngagementPrediction.objects.filter(post__user=self.request.user)

class TimeSeriesAnalysisViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    queryset = TimeSeriesAnalysis.objects.all()
    serializer_class = TimeSeriesAnalysisSerializer

    def get_queryset(self):
        return TimeSeriesAnalysis.objects.filter(user=self.request.user)
