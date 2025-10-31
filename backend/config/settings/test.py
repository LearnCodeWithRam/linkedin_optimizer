from .base import *
import os
from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()
# Use in-memory SQLite database for testing
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Use console email backend for testing
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Disable caching during tests
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}

# Use simple password hasher for faster tests
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.MD5PasswordHasher',
]

# Disable migrations during tests
class DisableMigrations:
    def __contains__(self, item):
        return True

    def __getitem__(self, item):
        return None

MIGRATION_MODULES = DisableMigrations()

# Celery test settings
CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_EAGER_PROPAGATES = True
BROKER_BACKEND = 'memory'

# Disable debug mode
DEBUG = False

# Mock external services
OPENAI_API_KEY = 'test-key'
HUGGINGFACE_API_KEY = 'test-key'
LINKEDIN_CLIENT_ID = 'test-id'
LINKEDIN_CLIENT_SECRET = 'test-secret'

# File storage settings
DEFAULT_FILE_STORAGE = 'django.core.files.storage.InMemoryStorage'

# Reduce logging output during tests
import logging
logging.disable(logging.CRITICAL)
