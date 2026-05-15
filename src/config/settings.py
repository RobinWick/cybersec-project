"""
Django settings for cybersec-project.

FLAW 4 (A6:2017 - Security Misconfiguration):
  - DEBUG is True: exposes stack traces, local variable values, and installed apps on error pages.
  - SECRET_KEY is hardcoded: anyone who sees this repo can forge signed cookies and session tokens.
  - ALLOWED_HOSTS = ['*']: accepts requests with any Host header (HTTP Host header injection).

FIX for all three:
  import os
  DEBUG = os.environ.get('DEBUG', 'False') == 'True'
  SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
  ALLOWED_HOSTS = ['localhost', '127.0.0.1']
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# FLAW 4 start -----------------------------------------------------------------
SECRET_KEY = 'django-insecure-hardcoded-secret-key-cybersecproject-abc123xyz'

DEBUG = True

ALLOWED_HOSTS = ['*']
# FLAW 4 end -------------------------------------------------------------------


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pages',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/login/'
