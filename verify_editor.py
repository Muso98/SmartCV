import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client
from apps.users.models import User
from apps.cv.models import CV, Experience

def verify():
    # Setup
    username = 'testuser_editor'
    password = 'password123'
    if not User.objects.filter(username=username).exists():
        user = User.objects.create_user(username=username, password=password)
        print(f"Created user: {username}")
    else:
        user = User.objects.get(username=username)
        
    cv, created = CV.objects.get_or_create(user=user, title="Test CV")
    print(f"Created CV: {cv.id}")

    c = Client()
    print("Logging in...")
    login = c.login(username=username, password=password)
    if not login:
        print("Login FAILED")
        return

    # 1. Access Editor
    print("\n1. Testing Editor Page")
    resp = c.get(f'/cv/{cv.id}/edit/')
    if resp.status_code == 200:
        print("Editor Page: OK")
    else:
        print(f"Editor Page: FAILED ({resp.status_code})")

    # 2. Add Experience (HTMX)
    print("\n2. Testing Add Experience (HTMX)")
    resp = c.get(f'/cv/{cv.id}/experience/add/')
    if resp.status_code == 200 and b'experience_form.html' in resp.content or b'form' in resp.content:
        # Check for unique field in the form
        if b'name="company_uz"' in resp.content:
            print("Add Experience Form: OK")
        else:
             print("Add Experience Form: Content Mismatch")
    else:
        print(f"Add Experience Form: FAILED {resp.status_code}")

    # 3. Create real experience manually to test edit
    exp = Experience.objects.create(cv=cv, company_uz="Old Company")
    
    # 4. Edit Experience (HTMX POST)
    print("\n3. Testing Edit Experience (HTMX POST)")
    data = {
        'company_uz': 'New Company Tech',
        'position_uz': 'Senior Dev',
        'start_date': '2023-01-01'
    }
    resp = c.post(f'/cv/experience/{exp.id}/edit/', data)
    
    if resp.status_code == 200:
        if 'updatePreview' in resp.headers.get('HX-Trigger', ''):
             print("Edit Experience: OK (Triggered Update)")
             exp.refresh_from_db()
             if exp.company_uz == 'New Company Tech':
                 print("Data Saved: YES")
             else:
                 print("Data Saved: NO")
        else:
            print("Edit Experience: Warning (No HX-Trigger)")
    else:
        print(f"Edit Experience: FAILED {resp.status_code}")

    # 4.1 Test Reordering
    print("\n4. Testing Reordering")
    # Create another experience item to have at least 2
    exp2 = Experience.objects.create(cv=cv, company_uz="Older Company", order=1)
    
    # Send reorder request: put exp2 first, exp second
    reorder_data = {
        'ids[]': [exp2.id, exp.id]
    }
    resp = c.post(f'/cv/{cv.id}/experience/reorder/', reorder_data)
    if resp.status_code == 200:
        exp.refresh_from_db()
        exp2.refresh_from_db()
        if exp2.order == 0 and exp.order == 1:
            print("Reorder: OK (Order Updated)")
        else:
            print(f"Reorder: FAILED (Expected exp2=0, exp=1. Got exp2={exp2.order}, exp={exp.order})")
    else:
        print(f"Reorder: FAILED {resp.status_code}")

    # 4.2 Test Preview
    print("\n5. Testing Preview Update")
    resp = c.get(f'/cv/{cv.id}/preview/')
    if resp.status_code == 200:
        if b'Generated via SmartCV' in resp.content and b'Older Company' in resp.content:
            print("Preview Page: OK (Content Loaded)")
        else:
            print("Preview Page: FAILED (Content Mismatch)")
    else:
        print(f"Preview Page: FAILED {resp.status_code}")

    # 6. Delete Experience
    print("\n6. Testing Delete Experience")
    resp = c.delete(f'/cv/experience/{exp.id}/delete/')
    if resp.status_code == 200:
        if not Experience.objects.filter(id=exp.id).exists():
             print("Delete Experience: OK")
        else:
             print("Delete Experience: Data still exists")
    else:
        print(f"Delete Experience: FAILED {resp.status_code}")

if __name__ == '__main__':
    verify()
