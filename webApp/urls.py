from django.urls import path
from . import views

urlpatterns = [
     path('', views.base_view, name='home'),
     #path('base/', views.base_view, name='base'),
     path('home/', views.home_view, name='home'),
     path('contact/', views.contact_view, name='contact'),
     path('about_us/', views.about_us_view, name='about_us'),
     path('gallery/', views.gallery_view, name='gallery'),
     path('services/', views.services_view, name='services'),
]