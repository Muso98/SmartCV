import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from modeltranslation.translator import translator
from apps.cv.models import Education, Experience, ScientificWork

print("Checking Education registration...")
try:
    opts = translator.get_options_for_model(Education)
    print(f"Education is REGISTERED. Options: {opts}")
except Exception as e:
    print(f"Education NOT registered or error: {e}")

print("Checking Experience registration...")
try:
    opts = translator.get_options_for_model(Experience)
    print(f"Experience is REGISTERED. Options: {opts}")
except Exception as e:
    print(f"Experience NOT registered or error: {e}")
