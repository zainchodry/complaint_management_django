from django.urls import path
from . views import *
from django.contrib.auth import views as auth_views
from . forms import LoginForm

urlpatterns = [
    path('', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html', authentication_form=LoginForm), name='login'),
    path('logout/', logout, name='logout'),
    path('profile/edit/', profile_edit, name='profile_edit'),
]