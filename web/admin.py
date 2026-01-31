from django.contrib import admin
from .models import Video


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('uploaded_at', 'original_filename')
    readonly_fields = ('uploaded_at', 'original_filename')
    list_filter = ('uploaded_at',)
    date_hierarchy = 'uploaded_at'

    def has_add_permission(self, request):
        return False