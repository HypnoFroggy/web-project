from django.db import models
from django.utils import timezone
import os


def video_upload_path(instance, filename):
    return f'videos/{filename}'


class Video(models.Model):
    video_file = models.FileField(
        upload_to=video_upload_path,
        verbose_name='Видео файл'
    )
    uploaded_at = models.DateTimeField(
        default=timezone.now,
        verbose_name='Дата загрузки'
    )
    original_filename = models.CharField(
        max_length=255,
        verbose_name='Оригинальное имя файла',
        blank=True
    )

    class Meta:
        verbose_name = 'Видео'
        verbose_name_plural = 'Видео'
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Видео от {self.uploaded_at.strftime('%d.%m.%Y %H:%M')}"

    def save(self, *args, **kwargs):
        if self.video_file and not self.original_filename:
            self.original_filename = self.video_file.name
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.video_file and os.path.isfile(self.video_file.path):
            os.remove(self.video_file.path)
        super().delete(*args, **kwargs)