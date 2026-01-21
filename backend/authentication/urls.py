from django.urls import path

# these will cause an error right now because they aren't yet defined
from .views import verify_login, save_register, logout_user

urlpatterns = [
    # creates authentication/login, authentication/register, and authentication/logout paths (the last of which isn't part of the frontend auth form but will be used to create logout functionality on the main dashboard)
    path('login', verify_login, name='login'),
    path('register', save_register, name='register'), 
    path('logout', logout_user, name='logout')
]