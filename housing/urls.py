
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_housing, name='add_housing'),
    path('search/', views.housing_search, name='housing_search'),
    path('', views.housing_list, name='housing_list'),
    path('<int:pk>/', views.housing_detail, name='housing_detail'),
]
