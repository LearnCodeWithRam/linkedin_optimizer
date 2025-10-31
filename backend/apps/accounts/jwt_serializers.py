from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

User = get_user_model()


class EmailTokenObtainPairSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        
        # Find user by email
        try:
            user = User.objects.get(email=username)
            print("User ID type:", type(user.id))
        except User.DoesNotExist:
            raise serializers.ValidationError('Invalid email or password.')
        
        # Check password
        if not user.check_password(password):
            raise serializers.ValidationError('Invalid email or password.')
        
        # Check if active
        if not user.is_active:
            raise serializers.ValidationError('User account is disabled.')
        
        # Generate tokens safely
        refresh = RefreshToken.for_user(user)
        refresh['user_id'] = str(user.id)
        refresh['email'] = user.email
        refresh['role'] = str(user.role)
        refresh['name'] = user.get_full_name() or ''
        
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': {
                'id': str(user.id),
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'role': str(user.role),
            }
        }
