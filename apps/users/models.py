from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    """
    Custom user model with additional profile fields.
    """
    avatar = models.ImageField(_("Avatar"), upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(_("Bio"), blank=True, null=True)
    phone_number = models.CharField(_("Phone Number"), max_length=20, blank=True, null=True)
    linkedin_url = models.URLField(_("LinkedIn URL"), blank=True, null=True)
    github_url = models.URLField(_("GitHub URL"), blank=True, null=True)
    
    def __str__(self):
        return self.username
