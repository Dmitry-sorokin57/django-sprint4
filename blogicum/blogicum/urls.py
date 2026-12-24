from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from blog.views import registration

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/registration/', registration, name='registration'),
    path('auth/', include('django.contrib.auth.urls')),
    path('pages/', include('pages.urls')),
    path('', include('blog.urls')),
]

handler403 = 'pages.views.csrf_failure'
handler404 = 'pages.views.error_404'
handler500 = 'pages.views.error_500'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
