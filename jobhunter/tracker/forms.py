"""
Django-формы приложения JobHunter.

Модуль содержит ModelForm классы для:
- Создания и редактирования заявок (ApplicationForm)
- Создания компаний (CompanyForm)
- Регистрации пользователей (RegisterForm)

Все формы стилизованы под Bootstrap 5.
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Application, Company


class ApplicationForm(forms.ModelForm):
    """
    Форма для создания и редактирования заявки на работу.
    
    Поля формы стилизованы под Bootstrap 5.
    Поле date_applied использует HTML5 datetime-local input.
    
    Fields:
        company: Выпадающий список компаний (form-select).
        position: Текстовое поле для должности (form-control).
        status: Выпадающий список статусов (form-select).
        date_applied: Поле даты и времени (datetime-local).
        notes: Многострочное текстовое поле (textarea).
    
    Example:
        >>> form = ApplicationForm(data={
        ...     'company': 1,
        ...     'position': 'Developer',
        ...     'status': 'Applied',
        ...     'date_applied': '2024-01-15T10:30'
        ... })
        >>> form.is_valid()
        True
    """
    
    class Meta:
        model = Application
        fields = ['company', 'position', 'status', 'date_applied', 'notes']
        widgets = {
            'company': forms.Select(attrs={'class': 'form-select'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'date_applied': forms.DateTimeInput(
                attrs={'type': 'datetime-local', 'class': 'form-control'},
                format='%Y-%m-%dT%H:%M'
            ),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        """
        Инициализация формы с настройкой формата даты.
        
        Устанавливает формат ввода для поля date_applied,
        совместимый с HTML5 datetime-local.
        """
        super().__init__(*args, **kwargs)
        self.fields['date_applied'].input_formats = ['%Y-%m-%dT%H:%M']


class CompanyForm(forms.ModelForm):
    """
    Форма для создания новой компании.
    
    Все поля стилизованы под Bootstrap 5 (form-control).
    
    Fields:
        name: Название компании (обязательное).
        website: URL сайта компании (опционально).
        location: Местоположение компании (опционально).
    
    Example:
        >>> form = CompanyForm(data={
        ...     'name': 'Яндекс',
        ...     'website': 'https://yandex.ru',
        ...     'location': 'Москва'
        ... })
        >>> form.is_valid()
        True
    """
    
    class Meta:
        model = Company
        fields = ['name', 'website', 'location']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'website': forms.URLInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
        }


class RegisterForm(UserCreationForm):
    """
    Расширенная форма регистрации пользователя.
    
    Добавляет обязательное поле email к стандартной форме
    UserCreationForm. Все поля стилизованы под Bootstrap 5.
    
    Fields:
        username: Имя пользователя (обязательное).
        email: Email адрес (обязательное, добавлено).
        password1: Пароль (обязательное).
        password2: Подтверждение пароля (обязательное).
    
    Note:
        Наследуется от UserCreationForm, поэтому включает
        встроенную валидацию паролей Django.
    
    Example:
        >>> form = RegisterForm(data={
        ...     'username': 'testuser',
        ...     'email': 'test@example.com',
        ...     'password1': 'complexpassword123',
        ...     'password2': 'complexpassword123'
        ... })
    """
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        """
        Инициализация формы с добавлением Bootstrap-классов.
        
        Добавляет CSS-класс 'form-control' ко всем полям формы
        для корректного отображения в Bootstrap.
        """
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})