import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model
User = get_user_model()
from django.urls import reverse

def verify_auth():
    c = Client()
    
    # 1. Test Signup
    print("1. Testing Signup...")
    username = 'newuser_auth'
    password = 'StrongPassword123!@#'
    email = 'newuser@example.com'
    
    # Clean up previous run
    if User.objects.filter(username=username).exists():
        User.objects.get(username=username).delete()
    
    signup_url = reverse('users:signup')
    resp = c.post(signup_url, {
        'username': username,
        'password1': password,
        'password2': password,
    }, follow=True)
    
    if resp.status_code == 200:
        if User.objects.filter(username=username).exists():
             print(f"Signup: OK. User '{username}' created.")
             # Check if logged in (session should have _auth_user_id)
             if '_auth_user_id' in c.session:
                 print("Signup: OK. User logged in automatically.")
             else:
                 print("Signup: FAILED. User NOT logged in.")
        else:
             print("Signup: FAILED. User not created.")
             print(resp.content[:500])
    else:
        print(f"Signup Request FAILED: {resp.status_code}")

    c.logout()

    # 2. Test Login
    print("\n2. Testing Login...")
    login_url = reverse('users:login')
    resp = c.post(login_url, {
        'username': username,
        'password': password
    }, follow=True)
    
    if resp.status_code == 200:
        if '_auth_user_id' in c.session:
             print(f"Login: OK. User '{username}' logged in.")
        else:
             print("Login: FAILED. Session not established.")
    else:
        print(f"Login Request FAILED: {resp.status_code}")

    # 3. Test Logout
    print("\n3. Testing Logout...")
    logout_url = reverse('users:logout')
    resp = c.post(logout_url, follow=True) # LogoutView requires POST usually
    
    if resp.status_code == 200:
        if '_auth_user_id' not in c.session:
             print("Logout: OK. Session cleared.")
        else:
             print("Logout: FAILED. User still logged in.")
    else:
        print(f"Logout Request FAILED: {resp.status_code}")

if __name__ == '__main__':
    verify_auth()
