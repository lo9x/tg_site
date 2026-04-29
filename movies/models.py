from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    duration = models.PositiveIntegerField(help_text="Длительность в минутах", verbose_name="Длительность (мин)")
    rating = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True, verbose_name="Рейтинг")
    watched = models.BooleanField(default=False, verbose_name="Просмотрено")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Добавлено")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Фильм/Сериал"
        verbose_name_plural = "Фильмы/Сериалы"
        ordering = ['-created_at']