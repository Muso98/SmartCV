from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    # LogoutView in Django 5.0+ might need to be POST strictly, but for simplicity we use standard import logic.
    # If using Django 5, standard LogoutView handles POST by default. GET might be deprecated.
    # Let's use the class based view we defined.
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
]
