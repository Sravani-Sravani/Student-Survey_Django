"""
URL configuration for ExtraCredit project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from ExtraCredit import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('submit/', views.submit_survey, name='submit_survey'),
    path('edit/<int:id>/', views.edit_survey, name='edit_survey'),
    path('delete/<int:id>/', views.delete_survey, name='delete_survey'),
    path('submissions/', views.view_surveys, name='view_surveys'),
    path('about/', views.about, name='about'),

]