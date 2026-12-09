

from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('housing/', include('housing.urls')),
    path('roommates/', include('roommates.urls')),
    path('requests/', include('roommate_requests.urls')),
    path('', views.home, name='home'),
]
