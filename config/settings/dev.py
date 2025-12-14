from .base import *
from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
DEBUG = True
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
ADMIN_URL = os.getenv("DJANGO_ADMIN_URL", "admin")

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}