from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from GYMAPP.views import add_trainer

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('GYMAPP.urls')),
    path('add_trainer/', add_trainer , name='add_trainer_url'),
]