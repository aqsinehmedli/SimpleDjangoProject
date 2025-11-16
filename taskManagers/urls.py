from django.urls import path
from . import views
from django.contrib import admin
from Accounts import views as account_views
from django.contrib.auth import views as auth_views
from taskManagers import views as task_views
# http://127.0.0.1:8000/
# http://127.0.0.1:8000/login/
# http://127.0.0.1:8000/logout/
# http://127.0.0.1:8000/register/
# http://127.0.0.1:8000/task/create/
# http://127.0.0.1:8000/task/5/update/
# http://127.0.0.1:8000/task/5/delete/
# http://127.0.0.1:8000/task/5/  --- Details



urlpatterns = [
    path("", views.home,name="home"),
    path("create/", views.taskCreate,name="create"),
    path("update/<int:id>/", views.taskUpdate,name="update"),
    path("delete/<int:id>/", views.Delete,name="delete"),
    path("list/", views.List,name="list"),
   path('register/', account_views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(
        next_page='login'
    ), name='logout'),
]