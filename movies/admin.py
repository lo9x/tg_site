from django.contrib import admin
from .models import Movie

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'duration', 'rating', 'watched', 'created_at')
    list_filter = ('watched',)
    search_fields = ('title',)