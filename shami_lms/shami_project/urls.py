from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts.views import toxic_login, toxic_admin

urlpatterns = [
    path('toxic/', toxic_login, name='toxic_login'),
    path('toxic/panel/', toxic_admin, name='toxic_admin'),
    path('', include('subjects.urls')),
    path('accounts/', include('accounts.urls')),
    path('quizzes/', include('quizzes.urls')),
    path('reports/', include('reports.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)