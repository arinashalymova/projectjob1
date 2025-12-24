"""
Модели данных приложения JobHunter.

Этот модуль содержит ORM-модели для хранения информации о компаниях
и заявках на работу пользователей.
"""

from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Company(models.Model):
    """
    Модель компании-работодателя.
    
    Хранит информацию о компаниях, в которые пользователь
    отправляет отклики на вакансии.
    
    Attributes:
        name (str): Название компании (обязательное поле).
        website (str): URL сайта компании (опционально).
        location (str): Местоположение/город компании (опционально).
    
    Example:
        >>> company = Company.objects.create(
        ...     name="Яндекс",
        ...     website="https://yandex.ru",
        ...     location="Москва"
        ... )
        >>> str(company)
        'Яндекс'
    """
    
    name = models.CharField(max_length=255, verbose_name='Название компании')
    website = models.URLField(blank=True, verbose_name='Сайт компании')
    location = models.CharField(max_length=255, blank=True, verbose_name='Местоположение')

    class Meta:
        verbose_name = 'Компания'
        verbose_name_plural = 'Компании'
        ordering = ['name']

    def __str__(self) -> str:
        """Возвращает строковое представление компании (название)."""
        return self.name

    def get_absolute_url(self) -> str:
        """
        Возвращает URL для перенаправления после создания компании.
        
        Returns:
            str: URL списка заявок.
        """
        return reverse('tracker:application_list')


class Application(models.Model):
    """
    Модель заявки (отклика) на вакансию.
    
    Хранит информацию об откликах пользователя на вакансии,
    включая компанию, должность, статус и заметки.
    
    Attributes:
        company (Company): Связь с компанией (ForeignKey).
        position (str): Название должности.
        status (str): Статус заявки (Applied/Interview/Offer/Rejected).
        date_applied (datetime): Дата и время отклика.
        user (User): Пользователь, создавший заявку (ForeignKey).
        notes (str): Дополнительные заметки (опционально).
        created_at (datetime): Дата создания записи (auto).
        updated_at (datetime): Дата последнего обновления (auto).
    
    Example:
        >>> app = Application.objects.create(
        ...     company=company,
        ...     position="Backend Developer",
        ...     status="Applied",
        ...     date_applied=timezone.now(),
        ...     user=user
        ... )
        >>> str(app)
        'Backend Developer @ Яндекс'
    """
    
    STATUS_CHOICES = [
        ('Applied', 'Отправлено'),
        ('Interview', 'Интервью'),
        ('Offer', 'Оффер'),
        ('Rejected', 'Отказ'),
    ]

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='applications',
        verbose_name='Компания'
    )
    position = models.CharField(max_length=255, verbose_name='Должность')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Applied',
        verbose_name='Статус'
    )
    date_applied = models.DateTimeField(verbose_name='Дата отклика')
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='applications',
        verbose_name='Пользователь'
    )
    notes = models.TextField(blank=True, verbose_name='Заметки')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-date_applied']

    def __str__(self) -> str:
        """Возвращает строковое представление: 'Должность @ Компания'."""
        return f'{self.position} @ {self.company.name}'

    def get_absolute_url(self) -> str:
        """
        Возвращает URL для перенаправления после создания/обновления.
        
        Returns:
            str: URL списка заявок.
        """
        return reverse('tracker:application_list')

    def get_status_badge_class(self) -> str:
        """
        Возвращает CSS-класс Bootstrap для отображения статуса.
        
        Используется в шаблонах для цветовой индикации статуса заявки.
        
        Returns:
            str: CSS-класс Bootstrap badge (bg-primary, bg-warning, etc.)
        
        Example:
            >>> app.status = 'Offer'
            >>> app.get_status_badge_class()
            'bg-success'
        """
        status_classes = {
            'Applied': 'bg-primary',
            'Interview': 'bg-warning text-dark',
            'Offer': 'bg-success',
            'Rejected': 'bg-danger',
        }
        return status_classes.get(self.status, 'bg-secondary')