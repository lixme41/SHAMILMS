from django.urls import path
from . import views

urlpatterns = [
    path('progress/', views.student_progress, name='student_progress'),
    path('certificate/<int:certificate_id>/', views.view_certificate, name='view_certificate'),
    path('certificate/<int:certificate_id>/download/', views.download_certificate, name='download_certificate'),
]