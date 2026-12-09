from django.urls import path
from . import views

urlpatterns = [
    path(
        'send/<int:user_id>/<int:listing_id>/',
        views.send_request,
        name='send_request'
    ),

    path('received/', views.received_requests,
         name='received_requests'),

    path('sent/', views.sent_requests,
         name='sent_requests'),

    path('accept/<int:request_id>/',
         views.accept_request,
         name='accept_request'),

    path('reject/<int:request_id>/',
         views.reject_request,
         name='reject_request'),
]
