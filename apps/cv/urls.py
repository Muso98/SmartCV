from django.urls import path
from . import views

app_name = 'cv'

urlpatterns = [
    path('create/', views.create_cv, name='create_cv'),
    path('<int:pk>/edit/', views.CVEditView.as_view(), name='editor'),
    path('experience/<int:pk>/', views.get_experience, name='get_experience'),
    path('experience/<int:pk>/edit/', views.edit_experience, name='edit_experience'),
    path('experience/<int:pk>/delete/', views.delete_experience, name='delete_experience'),
    path('<int:pk>/experience/reorder/', views.reorder_experience, name='reorder_experience'),
    path('<int:pk>/experience/reorder/', views.reorder_experience, name='reorder_experience'),
    path('<int:pk>/experience/add/', views.add_experience, name='add_experience'),
    path('<int:pk>/experience/add/', views.add_experience, name='add_experience'),
    path('<int:pk>/preview/', views.preview_cv, name='preview'),
    path('<int:pk>/download/', views.download_cv_pdf, name='download_pdf'),
]
