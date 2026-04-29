from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'duration', 'rating', 'watched']
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'duration': 'Длительность (мин)',
            'rating': 'Рейтинг (0-10)',
            'watched': 'Просмотрено',
        }