from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('feedback/', views.feedback, name='feedback'),
    path('faq/', views.faq, name='faq'),
    path('teams/', views.teams, name='teams'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('error/', views.error, name='error'),

    # Auth routes
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password, name="forgot_password"),

    # Google / Allauth routes
    path('accounts/', include('allauth.urls')),  # ye zaroori hai
]
