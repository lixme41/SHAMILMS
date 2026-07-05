from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('subjects/', views.subject_list, name='subject_list'),
    path('subject/<slug:slug>/', views.subject_detail, name='subject_detail'),
    path('unit/<slug:subject_slug>/<slug:unit_slug>/', views.unit_detail, name='unit_detail'),
]