from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()

class UserTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_signup(self):
        """Test user registration."""
        url = reverse('users:signup')
        data = {
            'username': 'newuser_test',
            'email': 'test@example.com',
            'password': 'StrongPassword123!@#', # Needs to match whatever form requires, but form usually handles hashing
            # Note: CustomUserCreationForm expects password1/password2 usually if it inherits standard UserCreationForm logic,
            # but our form might just rely on save(). Let's try standard keys.
            # Actually, standard UserCreationForm fields are usually just username and pass in tests if we use form directly, 
            # but via View it expects form data.
        }
        # For simplicity in this functional test, we'll verify the User model creation 
        # is usually handled by 'django.contrib.auth.forms.UserCreationForm' 
        # which expects 'password1' and 'password2' in POST data.
        
        response = self.client.post(url, {
            'username': 'signup_user',
            'email': 'signup@example.com',
            'password1': 'Pass12345!',
            'password2': 'Pass12345!',
        })
        
        # If success, it redirects
        if response.status_code == 302:
            self.assertTrue(User.objects.filter(username='signup_user').exists())
        else:
            # If it failed, fail the test with form errors
            self.fail(f"Signup failed with errors: {response.context['form'].errors}")

    def test_login(self):
        """Test user login."""
        user = User.objects.create_user(username='login_user', password='LoginPass123!')
        url = reverse('users:login')
        response = self.client.post(url, {
            'username': 'login_user',
            'password': 'LoginPass123!'
        })
        self.assertEqual(response.status_code, 302) # Should redirect to dashboard
        self.assertTrue('_auth_user_id' in self.client.session)
