from django.shortcuts import render
from django.conf import settings
from django.http import HttpResponse
from pathlib import Path

def home(request):
    file_path = Path(settings.BASE_DIR) / 'timetable' / 'static' / 'index.html'
    return HttpResponse(file_path.read_text(encoding='utf-8'))