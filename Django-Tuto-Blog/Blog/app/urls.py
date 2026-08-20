from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


app_name = 'app'

# urls de l'application
urlpatterns = [
    path('', views.PostList.as_view(), name='home'),
    path('<slug:slug>/', views.DetailsViewPost.as_view(), name='post_details'),
    path('dashboard/', views.dashboard, name='dashboard'),
]

# urls des media
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)