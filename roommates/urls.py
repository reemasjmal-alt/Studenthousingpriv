
from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.roommate_profile, name='roommate_profile'),
]
