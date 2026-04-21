from django.urls import path, include
from . import views as vw



urlpatterns=[
    path('', vw.user_home_page, name="home"),
    path('list_create_user/' ,vw.list_create_user, name="home/_pg"),
    path('login_user/', vw.login_user, name="register_user")
]