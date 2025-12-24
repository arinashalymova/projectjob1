"""
Сериализаторы и ViewSets для REST API приложения JobHunter.

Модуль предоставляет:
- Сериализаторы для преобразования моделей в JSON и обратно
- ViewSets для CRUD-операций через REST API

API требует аутентификации для всех операций.
"""

from rest_framework import serializers, viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Application, Company


class CompanySerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Company.
    
    Преобразует объекты Company в JSON и обратно.
    Используется в CompanyViewSet для REST API.
    
    Fields:
        id (int): Уникальный идентификатор компании (read-only).
        name (str): Название компании.
        website (str): URL сайта компании.
        location (str): Местоположение компании.
    
    Example JSON:
        {
            "id": 1,
            "name": "Яндекс",
            "website": "https://yandex.ru",
            "location": "Москва"
        }
    """
    
    class Meta:
        model = Company
        fields = ['id', 'name', 'website', 'location']


class ApplicationSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Application.
    
    Включает дополнительное поле company_name для удобства
    отображения названия компании без дополнительного запроса.
    
    Fields:
        id (int): Уникальный идентификатор заявки (read-only).
        company (int): ID связанной компании.
        company_name (str): Название компании (read-only, вычисляемое).
        position (str): Название должности.
        status (str): Статус заявки (Applied/Interview/Offer/Rejected).
        date_applied (datetime): Дата отклика.
        notes (str): Заметки.
        created_at (datetime): Дата создания (read-only).
        updated_at (datetime): Дата обновления (read-only).
    
    Example JSON:
        {
            "id": 1,
            "company": 1,
            "company_name": "Яндекс",
            "position": "Backend Developer",
            "status": "Interview",
            "date_applied": "2024-01-15T10:30:00Z",
            "notes": "Назначено интервью",
            "created_at": "2024-01-15T10:30:00Z",
            "updated_at": "2024-01-16T14:00:00Z"
        }
    """
    
    company_name = serializers.CharField(source='company.name', read_only=True)

    class Meta:
        model = Application
        fields = [
            'id', 'company', 'company_name', 'position',
            'status', 'date_applied', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class ApplicationViewSet(viewsets.ModelViewSet):
    """
    ViewSet для CRUD-операций с заявками через REST API.
    
    Обеспечивает полный набор CRUD-операций:
    - GET /api/applications/ — список заявок
    - POST /api/applications/ — создание заявки
    - GET /api/applications/{id}/ — детали заявки
    - PUT /api/applications/{id}/ — полное обновление
    - PATCH /api/applications/{id}/ — частичное обновление
    - DELETE /api/applications/{id}/ — удаление
    
    Особенности:
    - Требует аутентификации (IsAuthenticated)
    - Фильтрует заявки по текущему пользователю
    - Автоматически привязывает новые заявки к пользователю
    
    Attributes:
        serializer_class: ApplicationSerializer для сериализации.
        permission_classes: Список классов разрешений [IsAuthenticated].
    """
    
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Возвращает только заявки текущего пользователя.
        
        Обеспечивает изоляцию данных: каждый пользователь
        видит и может управлять только своими заявками.
        
        Returns:
            QuerySet: Заявки текущего пользователя.
        """
        return Application.objects.filter(user=self.request.user)

    def perform_create(self, serializer) -> None:
        """
        Создаёт новую заявку, привязывая её к текущему пользователю.
        
        Args:
            serializer: Валидированный ApplicationSerializer.
        """
        serializer.save(user=self.request.user)


class CompanyViewSet(viewsets.ModelViewSet):
    """
    ViewSet для CRUD-операций с компаниями через REST API.
    
    Обеспечивает полный набор CRUD-операций:
    - GET /api/companies/ — список всех компаний
    - POST /api/companies/ — создание компании
    - GET /api/companies/{id}/ — детали компании
    - PUT /api/companies/{id}/ — полное обновление
    - PATCH /api/companies/{id}/ — частичное обновление
    - DELETE /api/companies/{id}/ — удаление
    
    Note:
        Компании общие для всех пользователей (не фильтруются по user).
        Требует аутентификации для всех операций.
    
    Attributes:
        queryset: Все компании в базе данных.
        serializer_class: CompanySerializer для сериализации.
        permission_classes: Список классов разрешений [IsAuthenticated].
    """
    
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]