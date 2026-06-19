from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='register'),
    path('signin/', views.signin, name='login'),
    path('signout/', views.signout, name='logout'),
    path('apply/', views.create_application, name='create_request'),
    path('my/', views.my_applications, name='my_applications'), 
    path('my/', views.my_applications, name='my_requests'),
    path('feedback/<int:application_id>/', views.give_feedback, name='leave_review'),
    path('admin_panel/', views.admin_dashboard, name='admin_panel'),
]