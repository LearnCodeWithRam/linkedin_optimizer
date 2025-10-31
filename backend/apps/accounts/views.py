from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, get_user_model
from django.shortcuts import redirect
from django.conf import settings
import requests
import logging

from .models import UserPreference
from .serializers import (
    UserSerializer,
    UserPreferenceSerializer,
    RegisterSerializer,
    LoginSerializer,
    ChangePasswordSerializer,
)

User = get_user_model()
logger = logging.getLogger(__name__)


class RegisterView(generics.CreateAPIView):
    """User registration endpoint."""
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Generate tokens
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    """User login endpoint."""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = authenticate(
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password']
        )
        
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': UserSerializer(user).data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            })
        
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )


class LogoutView(APIView):
    """User logout endpoint."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        try:
            refresh_token = request.data.get('refresh_token')
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'message': 'Successfully logged out'})
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class ProfileView(generics.RetrieveUpdateAPIView):
    """Get and update user profile."""
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        return self.request.user


class ChangePasswordView(APIView):
    """Change user password."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        if not user.check_password(serializer.validated_data['old_password']):
            return Response(
                {'error': 'Old password is incorrect'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        
        return Response({'message': 'Password changed successfully'})


class UserViewSet(viewsets.ModelViewSet):
    """CRUD operations for users."""
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == User.Role.ADMIN:
            return User.objects.all()
        return User.objects.filter(id=user.id)
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user details."""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class UserPreferenceViewSet(viewsets.ModelViewSet):
    """CRUD operations for user preferences."""
    serializer_class = UserPreferenceSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return UserPreference.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LinkedInConnectView(APIView):
    """Initiate LinkedIn OAuth flow."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Build LinkedIn OAuth URL
        auth_url = (
            f"https://www.linkedin.com/oauth/v2/authorization?"
            f"response_type=code&"
            f"client_id={settings.LINKEDIN_CLIENT_ID}&"
            f"redirect_uri={settings.LINKEDIN_REDIRECT_URI}&"
            f"scope={' '.join(settings.LINKEDIN_SCOPE)}"
        )
        return Response({'auth_url': auth_url})


class LinkedInCallbackView(APIView):
    """Handle LinkedIn OAuth callback."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        code = request.GET.get('code')
        if not code:
            return Response(
                {'error': 'No authorization code provided'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Exchange code for access token
        token_url = "https://www.linkedin.com/oauth/v2/accessToken"
        data = {
            'grant_type': 'authorization_code',
            'code': code,
            'redirect_uri': settings.LINKEDIN_REDIRECT_URI,
            'client_id': settings.LINKEDIN_CLIENT_ID,
            'client_secret': settings.LINKEDIN_CLIENT_SECRET,
        }
        
        try:
            response = requests.post(token_url, data=data)
            response.raise_for_status()
            token_data = response.json()
            
            # Save tokens to user
            user = request.user
            user.linkedin_access_token = token_data.get('access_token')
            user.linkedin_refresh_token = token_data.get('refresh_token')
            user.save()
            
            return Response({
                'message': 'LinkedIn account connected successfully',
                'connected': True
            })
        
        except requests.exceptions.RequestException as e:
            logger.exception(f"LinkedIn OAuth error: {str(e)}")
            return Response(
                {'error': 'Failed to connect LinkedIn account'},
                status=status.HTTP_400_BAD_REQUEST
            )


class LinkedInDisconnectView(APIView):
    """Disconnect LinkedIn account."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        user = request.user
        user.linkedin_access_token = None
        user.linkedin_refresh_token = None
        user.linkedin_id = None
        user.save()
        
        return Response({
            'message': 'LinkedIn account disconnected successfully',
            'connected': False
        })













# from django.contrib.auth import authenticate
# from django.utils.translation import gettext_lazy as _
# from rest_framework import generics, status, views
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from rest_framework.response import Response
# from rest_framework_simplejwt.tokens import RefreshToken
# from rest_framework_simplejwt.views import TokenObtainPairView

# from apps.accounts.models import User, UserPreference
# from apps.accounts.permissions import IsAdmin, IsOwner
# from apps.accounts.serializers import (
#     UserSerializer, UserCreateSerializer, UserUpdateSerializer,
#     ChangePasswordSerializer, LinkedInTokenSerializer, TokenResponseSerializer,
#     UserPreferenceSerializer, UserPreferenceUpdateSerializer
# )

# class LoginView(TokenObtainPairView):
#     def post(self, request, *args, **kwargs):
#         email = request.data.get('email')
#         password = request.data.get('password')
        
#         user = authenticate(email=email, password=password)
#         if not user:
#             return Response(
#                 {'error': _('Invalid credentials')},
#                 status=status.HTTP_401_UNAUTHORIZED
#             )
        
#         refresh = RefreshToken.for_user(user)
#         response = Response({
#             'access': str(refresh.access_token),
#             'refresh': str(refresh),
#             'user': UserSerializer(user).data
#         })
        
#         # Set refresh token as an HTTP-only cookie
#         response.set_cookie(
#             'refresh_token',
#             str(refresh),
#             httponly=True,
#             samesite='Lax',
#             secure=not request.META.get('HTTP_HOST', '').startswith('localhost'),
#             max_age=7 * 24 * 60 * 60  # 7 days
#         )
        
#         return response

# class LogoutView(views.APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
#         try:
#             refresh_token = request.COOKIES.get('refresh_token')
#             token = RefreshToken(refresh_token)
#             token.blacklist()
            
#             response = Response(status=status.HTTP_205_RESET_CONTENT)
#             response.delete_cookie('refresh_token')
#             return response
#         except Exception:
#             return Response(status=status.HTTP_205_RESET_CONTENT)

# class LinkedInCallbackView(views.APIView):
#     permission_classes = [AllowAny]
#     serializer_class = LinkedInTokenSerializer

#     def post(self, request):
#         serializer = self.serializer_class(data=request.data)
#         serializer.is_valid(raise_exception=True)
        
#         # TODO: Implement LinkedIn OAuth logic
#         return Response({'message': 'Not implemented'}, status=status.HTTP_501_NOT_IMPLEMENTED)

# class UserListCreateView(generics.ListCreateAPIView):
#     queryset = User.objects.all()
#     permission_classes = [IsAuthenticated, IsAdmin]
    
#     def get_serializer_class(self):
#         if self.request.method == 'POST':
#             return UserCreateSerializer
#         return UserSerializer

# class CurrentUserView(generics.RetrieveUpdateAPIView):
#     serializer_class = UserSerializer
#     permission_classes = [IsAuthenticated]
    
#     def get_object(self):
#         return self.request.user
    
#     def get_serializer_class(self):
#         if self.request.method in ['PUT', 'PATCH']:
#             return UserUpdateSerializer
#         return UserSerializer

# class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = User.objects.all()
#     permission_classes = [IsAuthenticated, IsOwner|IsAdmin]
    
#     def get_serializer_class(self):
#         if self.request.method in ['PUT', 'PATCH']:
#             return UserUpdateSerializer
#         return UserSerializer

# class ChangePasswordView(generics.UpdateAPIView):
#     serializer_class = ChangePasswordSerializer
#     permission_classes = [IsAuthenticated]
    
#     def get_object(self):
#         return self.request.user
    
#     def update(self, request, *args, **kwargs):
#         user = self.get_object()
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
        
#         # Check old password
#         if not user.check_password(serializer.validated_data['old_password']):
#             return Response(
#                 {'old_password': [_('Wrong password.')]},
#                 status=status.HTTP_400_BAD_REQUEST
#             )
        
#         # Set new password
#         user.set_password(serializer.validated_data['new_password'])
#         user.save()
        
#         return Response(status=status.HTTP_204_NO_CONTENT)

# class UserPreferenceView(generics.RetrieveUpdateAPIView):
#     serializer_class = UserPreferenceSerializer
#     permission_classes = [IsAuthenticated]
    
#     def get_object(self):
#         preference, _ = UserPreference.objects.get_or_create(user=self.request.user)
#         return preference
    
#     def get_serializer_class(self):
#         if self.request.method in ['PUT', 'PATCH']:
#             return UserPreferenceUpdateSerializer
#         return UserPreferenceSerializer
