
from django.urls import path
from pages import views

urlpatterns = [
    path('', views.home, name='home'),  
    path('announcement/', views.announcement, name='announcement'),
    path('gallery/', views.gallery, name='gallery'),
]
