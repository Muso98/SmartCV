import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.users.forms import CustomUserCreationForm

def debug_form():
    data = {
        'username': 'debug_user',
        'email': 'debug@example.com',
        'password1': 'StrongPass123!',
        'password2': 'StrongPass123!',
    }
    form = CustomUserCreationForm(data=data)
    if form.is_valid():
        print("Form is VALID")
        user = form.save()
        print(f"User created: {user}")
        user.delete()
    else:
        print("Form is INVALID")
        print(form.errors)

if __name__ == '__main__':
    debug_form()
