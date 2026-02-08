from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

class CV(models.Model):
    TEMPLATE_CHOICES = [
        ('europass', 'Europass Classic'),
        ('modern', 'Modern Tech'),
        ('minimalist', 'Minimalist'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cvs')
    title = models.CharField(_("CV Title"), max_length=255, default="My CV")
    template_name = models.CharField(_("Template"), max_length=50, choices=TEMPLATE_CHOICES, default='europass')
    language = models.CharField(_("Primary Language"), max_length=10, default='uz', choices=settings.LANGUAGES)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.title}"

class Education(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='educations')
    # Institution
    institution_uz = models.CharField(_("Institution (UZ)"), max_length=255, blank=True)
    institution_ru = models.CharField(_("Institution (RU)"), max_length=255, blank=True)
    institution_en = models.CharField(_("Institution (EN)"), max_length=255, blank=True)
    
    # Degree
    degree_uz = models.CharField(_("Degree (UZ)"), max_length=255, blank=True)
    degree_ru = models.CharField(_("Degree (RU)"), max_length=255, blank=True)
    degree_en = models.CharField(_("Degree (EN)"), max_length=255, blank=True)
    
    start_date = models.DateField(_("Start Date"), null=True, blank=True)
    end_date = models.DateField(_("End Date"), null=True, blank=True)
    
    # Description
    description_uz = models.TextField(_("Description (UZ)"), blank=True)
    description_ru = models.TextField(_("Description (RU)"), blank=True)
    description_en = models.TextField(_("Description (EN)"), blank=True)
    
    class Meta:
        ordering = ['-end_date']

class Experience(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='experiences')
    # Company
    company_uz = models.CharField(_("Company (UZ)"), max_length=255, blank=True)
    company_ru = models.CharField(_("Company (RU)"), max_length=255, blank=True)
    company_en = models.CharField(_("Company (EN)"), max_length=255, blank=True)
    
    # Position
    position_uz = models.CharField(_("Position (UZ)"), max_length=255, blank=True)
    position_ru = models.CharField(_("Position (RU)"), max_length=255, blank=True)
    position_en = models.CharField(_("Position (EN)"), max_length=255, blank=True)
    
    start_date = models.DateField(_("Start Date"), null=True, blank=True)
    end_date = models.DateField(_("End Date"), null=True, blank=True)
    is_current = models.BooleanField(_("Current Job"), default=False)
    
    # Description
    description_en = models.TextField(_("Description (EN)"), blank=True)
    
    order = models.PositiveIntegerField(default=0, blank=True, null=True)

    class Meta:
        ordering = ['order', '-end_date']

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('programming', 'Programming'),
        ('ai', 'Artificial Intelligence'),
        ('soft', 'Soft Skills'),
        ('language', 'Language'),
        ('other', 'Other'),
    ]
    
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(_("Skill Name"), max_length=100)
    category = models.CharField(_("Category"), max_length=50, choices=CATEGORY_CHOICES, default='other')
    level = models.IntegerField(_("Level (1-100)"), default=50)

    def __str__(self):
        return self.name

class ScientificWork(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='scientific_works')
    # Title
    title_uz = models.CharField(_("Title (UZ)"), max_length=255, blank=True)
    title_ru = models.CharField(_("Title (RU)"), max_length=255, blank=True)
    title_en = models.CharField(_("Title (EN)"), max_length=255, blank=True)
    
    doi = models.CharField(_("DOI"), max_length=100, blank=True)
    date = models.DateField(_("Publication Date"), null=True, blank=True)
    link = models.URLField(_("Link"), blank=True)
    
    def __str__(self):
        return self.title_uz or self.title_en or "Untitled"
