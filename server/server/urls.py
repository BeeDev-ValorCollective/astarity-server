from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # userApp urls
    path('api/auth/', include('userApp.urls.auth_urls')),
    path('api/user/', include('userApp.urls.user_urls')),
]
