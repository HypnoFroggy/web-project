from django.shortcuts import render, redirect
from django.http import FileResponse, HttpResponse, JsonResponse
from django.conf import settings
from .forms import VideoUploadForm
from .models import Video
import os
from . import ai
from urllib.parse import urlencode
import json

def update_stats(action):
    """Обновляет статистику"""
    stats_file = 'stats.json'
    stats = dict()
    try:
        with open(stats_file, 'r', encoding='utf-8') as f:
            stats = json.load(f)
    except FileNotFoundError:
        stats = {"watched": 0, "downloaded": 0, "last_updated": ""}

    if action == 'watched':
        stats['watched'] += 1
    elif action == 'downloaded':
        stats['downloaded'] += 1

    with open(stats_file, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(stats)

    return stats


def get_stats():
    stats_file = 'stats.json'

    try:
        with open(stats_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"watched": 0, "downloaded": 0}

def index(request):
    context = {
        'form': VideoUploadForm(),
        'has_video': Video.objects.exists()
    }

    if request.method == 'POST':
        form = VideoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            video = Video(video_file=request.FILES['video'])
            video.save()
            ai.process_video(f"./media/videos/{request.FILES['video'].name}")
            base_url = '/video'
            query_params = {'filename': str(request.FILES['video'].name)}
            encoded_url = f"{base_url}?{urlencode(query_params)}"
            return redirect(encoded_url)
        else:
            context['form'] = form

    return render(request, 'web/index.html', context)


def video_page(request):
    try:
        video = Video.objects.get(original_filename=request.GET.get('filename'))
        video_path = video.video_file.path
        video_url = video.video_file.url
        if os.path.exists(video_path):
            file_size = os.path.getsize(video_path)
            file_size_mb = round(file_size / (1024 * 1024), 2)
            context = {
                'video_url': video_url,
                'video': video,
                'file_size': f"{file_size_mb} MB",
                'uploaded_at': video.uploaded_at.strftime('%d.%m.%Y %H:%M'),
                'original_filename': video.original_filename or 'video.mp4',
                'stats': get_stats()
            }
            return render(request, 'web/video.html', context)
    except Video.DoesNotExist:
        pass

    return render(request, 'web/video.html')


def download_video(request):
    try:
        video = Video.objects.latest('uploaded_at')
        video_path = video.video_file.path

        if os.path.exists(video_path):
            response = FileResponse(
                open(video_path, 'rb'),
                content_type='video/mp4'
            )
            filename = video.original_filename or 'video.mp4'
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
    except (Video.DoesNotExist, FileNotFoundError):
        pass

    return HttpResponse("Видео не найдено", status=404)
def increment_watched(request):
    """API для увеличения счетчика просмотров"""
    if request.method == 'POST':
        stats = update_stats('watched')
        return JsonResponse({'success': True, 'stats': stats})
    return JsonResponse({'success': False})
def clear_db(request):
    Video.objects.all().delete()
    return HttpResponse("база очищена")
def get_stats_api(request):
    """API для получения статистики"""
    return JsonResponse(get_stats())
