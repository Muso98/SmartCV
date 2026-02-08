from django.contrib import admin
from .models import CV, Education, Experience, Skill, ScientificWork

class EducationInline(admin.StackedInline):
    model = Education
    extra = 0

class ExperienceInline(admin.StackedInline):
    model = Experience
    extra = 0

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 0

class ScientificWorkInline(admin.StackedInline):
    model = ScientificWork
    extra = 0

@admin.register(CV)
class CVAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'language', 'is_published', 'updated_at')
    inlines = [EducationInline, ExperienceInline, SkillInline, ScientificWorkInline]

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    pass

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    pass

@admin.register(ScientificWork)
class ScientificWorkAdmin(admin.ModelAdmin):
    pass

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    pass
