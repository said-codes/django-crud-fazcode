"""
URL configuration for djangocrud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from tasks import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home,name='home'),
    path('signup/', views.signup, name='signup'),
    path('signout/', views.signout, name='signout'),
    path('signin/', views.signin, name='signin'),
    path('tasks/', views.tasks, name='tasks'),
    path('tasks_completed/', views.tasks_completed, name='tasks_completed'),
    path('tasks/create', views.task_create, name='task_create'),
    path('tasks/detailt/<int:task_id>/', views.task_detail, name='task_detail'),
    path('tasks/update/<int:task_id>/', views.task_update, name='task_update'),
    path('tasks/complete/<int:task_id>/', views.task_complete, name='task_complete'),
    path('tasks/uncomplete/<int:task_id>/', views.task_uncomplete, name='task_uncomplete'),
    path('tasks/delete/<int:task_id>/', views.task_delete, name='task_delete'),
]
