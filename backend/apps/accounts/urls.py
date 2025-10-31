from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'preferences', views.UserPreferenceViewSet, basename='preference')

app_name = 'accounts'

urlpatterns = [
    path('', include(router.urls)),
    
    # Authentication endpoints
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('change-password/', views.ChangePasswordView.as_view(), name='change_password'),
    
    # LinkedIn Integration
    path('linkedin/connect/', views.LinkedInConnectView.as_view(), name='linkedin_connect'),
    path('linkedin/callback/', views.LinkedInCallbackView.as_view(), name='linkedin_callback'),
    path('linkedin/disconnect/', views.LinkedInDisconnectView.as_view(), name='linkedin_disconnect'),
]