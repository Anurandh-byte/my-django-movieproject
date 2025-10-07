from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('movies/', include('movies.urls')),  # Add this line
    path('api/', include('movies.urls')),     # If you want to keep API also working
]
