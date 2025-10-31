"""
Import the appropriate settings module based on DJANGO_SETTINGS_MODULE environment variable.
"""
import os

# Determine which settings to use
settings_module = os.environ.get('DJANGO_SETTINGS_MODULE', 'config.settings.development')

if 'production' in settings_module:
    from .production import *
elif 'test' in settings_module:
    from .test import *
else:
    from .development import *