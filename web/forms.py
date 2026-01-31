from django import forms
from django.core.validators import FileExtensionValidator

class VideoUploadForm(forms.Form):
    video = forms.FileField(
        label='',
        help_text='',
        widget=forms.FileInput(attrs={
            'accept': 'video/*',
            'id': 'video-input',
            'hidden': True
        }),
        validators=[
            FileExtensionValidator(
                allowed_extensions=['mp4', 'avi', 'mov', 'wmv', 'flv', 'webm', 'mkv']
            )
        ]
    )