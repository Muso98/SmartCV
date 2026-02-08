from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import CV, Experience

User = get_user_model()

class CVTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.client = Client()
        self.cv = CV.objects.create(user=self.user, title='My Test CV')

    def test_cv_creation(self):
        """Test if CV is created correctly."""
        self.assertEqual(self.cv.title, 'My Test CV')
        self.assertEqual(CV.objects.count(), 1)

    def test_create_cv_view(self):
        """Test the create_cv view."""
        self.client.force_login(self.user)
        url = reverse('cv:create_cv')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302, "Should redirect to editor")
        self.assertEqual(CV.objects.count(), 2, "Should have created a new CV")

    def test_cv_edit_view_access(self):
        """Test access to CV edit view (must be logged in)."""
        url = reverse('cv:edit_cv', args=[self.cv.id])
        
        # Unauthorized access
        response = self.client.get(url)
        self.assertNotEqual(response.status_code, 200, "Should not access edit page without login")
        self.assertEqual(response.status_code, 302, "Should redirect to login")

        # Authorized access
        self.client.force_login(self.user)
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_pdf_download_fallback(self):
        """Test PDF download endpoint (should return HTML fallback if GTK3 missing)."""
        self.client.force_login(self.user)
        url = reverse('cv:download_pdf', args=[self.cv.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 200)
        # Check if we got PDF or HTML (Fallback)
        is_pdf = response['Content-Type'] == 'application/pdf'
        is_html = response['Content-Type'] == 'text/html'
        self.assertTrue(is_pdf or is_html)
