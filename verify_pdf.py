import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client
from apps.users.models import User
from apps.cv.models import CV

def verify_pdf():
    # Setup
    username = 'testuser_editor'
    password = 'password123'
    if not User.objects.filter(username=username).exists():
        user = User.objects.create_user(username=username, password=password)
    else:
        user = User.objects.get(username=username)
        
    cv, created = CV.objects.get_or_create(user=user, title="PDF Test CV")
    
    c = Client()
    c.login(username=username, password=password)
    
    # Test Download
    print(f"Testing PDF Download for CV {cv.id}...")
    try:
        resp = c.get(f'/cv/{cv.id}/download/')
        
        if resp.status_code == 200:
            print("Status Code: 200 OK")
            if resp['Content-Type'] == 'application/pdf':
                print("Content-Type: application/pdf OK")
                print(f"File Size: {len(resp.content)} bytes")
            elif resp['Content-Type'] == 'text/html':
                print("Content-Type: text/html (Fallback) OK")
                print("WARNING: GTK3 libraries likely missing, fell back to HTML.")
            else:
                print(f"Content-Type Mismatch: {resp['Content-Type']}")
        else:
            print(f"Request FAILED: {resp.status_code}")
            print(resp.content[:500]) # Print error snippet
            
    except Exception as e:
        print(f"Exception: {e}")

if __name__ == '__main__':
    verify_pdf()
