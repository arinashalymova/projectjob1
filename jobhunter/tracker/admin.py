"""
Конфигурация Django Admin для приложения JobHunter.

Настраивает отображение моделей Company и Application
в административной панели Django.
"""

from django.contrib import admin
from .models import Company, Application


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    """
    Административный интерфейс для модели Company.
    
    Настройки отображения:
        - list_display: Колонки в списке (название, локация, сайт)
        - search_fields: Поиск по названию и локации
    """
    
    list_display = ['name', 'location', 'website']
    search_fields = ['name', 'location']


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    """
    Административный интерфейс для модели Application.
    
    Настройки отображения:
        - list_display: Колонки в списке (должность, компания, статус, дата, пользователь)
        - list_filter: Фильтры по статусу и компании в боковой панели
        - search_fields: Поиск по должности и названию компании
        - date_hierarchy: Навигация по датам отклика
    """
    
    list_display = ['position', 'company', 'status', 'date_applied', 'user']
    list_filter = ['status', 'company']
    search_fields = ['position', 'company__name']
    date_hierarchy = 'date_applied'