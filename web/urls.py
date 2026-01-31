from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('video/', views.video_page, name='video_page'),
    path('video/download/', views.download_video, name='download_video'),
    path('clear', views.clear_db, name='clear_db'),  # создано чисто, чтобы бесшовно подчищать данные после тестов
    path('api/increment-watched/', views.increment_watched, name='increment_watched'),
    path('api/stats/', views.get_stats_api, name='get_stats_api'),
]
