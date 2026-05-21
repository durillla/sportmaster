"""
Definition of models for blog posts.
"""

from django.db import models
from django.urls import reverse
from datetime import datetime
from django.contrib import admin
from django.contrib.auth.models import User  # ДОБАВИТЬ ЭТУ СТРОКУ

class Blog(models.Model):
    """Модель для статей блога"""
    
    # Заголовок статьи
    title = models.CharField(
        max_length=100,
        verbose_name="Заголовок",
        help_text="Введите заголовок статьи"
    )
    
    # Краткое содержание
    description = models.TextField(
        max_length=500,
        verbose_name="Краткое содержание",
        help_text="Введите краткое описание статьи"
    )
    
    # Полное содержание
    content = models.TextField(
        verbose_name="Полное содержание",
        help_text="Введите полный текст статьи"
    )
    
    # Дата публикации
    posted = models.DateTimeField(
        default=datetime.now,
        db_index=True,
        verbose_name="Дата публикации"
    )
    
    # АВТОР (НОВОЕ ПОЛЕ)
    author = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name="Автор"
    )

    image = models.ImageField(
        upload_to='blog_images/',
        null=True,
        blank=True,
        verbose_name="Изображение статьи"
    )
    
    def get_absolute_url(self):
        """Возвращает URL для просмотра статьи"""
        return reverse('blogpost', args=[str(self.id)])
    
    def __str__(self):
        """Строковое представление модели (для админки)"""
        return self.title
    
    class Meta:
        ordering = ['-posted']
        verbose_name = "Статья блога"
        verbose_name_plural = "Статьи блога"

admin.site.register(Blog)