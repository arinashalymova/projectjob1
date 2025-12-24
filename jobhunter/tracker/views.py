"""
Представления (Views) приложения JobHunter.

Модуль содержит Class-Based Views для обработки HTTP-запросов:
- Главная страница с статистикой (Dashboard)
- CRUD-операции для заявок на работу
- Создание компаний
- Регистрация пользователей

Все views, кроме RegisterView, требуют аутентификации (LoginRequiredMixin).
"""

from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView

from .forms import ApplicationForm, CompanyForm, RegisterForm
from .models import Application, Company


class HomeView(LoginRequiredMixin, TemplateView):
    """
    Главная страница (Dashboard) со статистикой пользователя.
    
    Отображает:
    - Общее количество откликов пользователя
    - Разбивку откликов по статусам (Applied, Interview, Offer, Rejected)
    
    Attributes:
        template_name (str): Путь к шаблону страницы.
    
    Context:
        total (int): Общее количество заявок пользователя.
        stats (QuerySet): Статистика по статусам с подсчётом.
    """
    
    template_name = 'tracker/home.html'

    def get_context_data(self, **kwargs) -> dict:
        """
        Формирует контекст для шаблона с статистикой.
        
        Returns:
            dict: Контекст с ключами 'total' и 'stats'.
        """
        context = super().get_context_data(**kwargs)
        user_apps = Application.objects.filter(user=self.request.user)
        context['total'] = user_apps.count()
        context['stats'] = user_apps.values('status').annotate(count=Count('status'))
        return context


class ApplicationListView(LoginRequiredMixin, ListView):
    """
    Список всех заявок текущего пользователя.
    
    Отображает таблицу с откликами пользователя, отфильтрованную
    по текущему аутентифицированному пользователю.
    
    Attributes:
        model: Модель Application.
        template_name (str): Путь к шаблону списка.
        context_object_name (str): Имя переменной в контексте шаблона.
    """
    
    model = Application
    template_name = 'tracker/application_list.html'
    context_object_name = 'applications'

    def get_queryset(self):
        """
        Возвращает только заявки текущего пользователя.
        
        Returns:
            QuerySet: Отфильтрованный QuerySet заявок.
        """
        return Application.objects.filter(user=self.request.user)


class ApplicationCreateView(LoginRequiredMixin, CreateView):
    """
    Создание новой заявки на работу.
    
    Автоматически привязывает создаваемую заявку к текущему
    аутентифицированному пользователю.
    
    Attributes:
        model: Модель Application.
        form_class: Класс формы ApplicationForm.
        template_name (str): Путь к шаблону формы.
        success_url (str): URL для перенаправления после успешного создания.
    """
    
    model = Application
    form_class = ApplicationForm
    template_name = 'tracker/application_form.html'
    success_url = reverse_lazy('tracker:application_list')

    def form_valid(self, form) -> HttpResponse:
        """
        Обрабатывает валидную форму, привязывая заявку к пользователю.
        
        Args:
            form: Валидная форма ApplicationForm.
            
        Returns:
            HttpResponse: Перенаправление на success_url.
        """
        form.instance.user = self.request.user
        return super().form_valid(form)


class ApplicationUpdateView(LoginRequiredMixin, UpdateView):
    """
    Редактирование существующей заявки.
    
    Позволяет редактировать только заявки, принадлежащие
    текущему пользователю (через переопределённый get_queryset).
    
    Attributes:
        model: Модель Application.
        form_class: Класс формы ApplicationForm.
        template_name (str): Путь к шаблону формы.
        success_url (str): URL для перенаправления после успешного обновления.
    """
    
    model = Application
    form_class = ApplicationForm
    template_name = 'tracker/application_form.html'
    success_url = reverse_lazy('tracker:application_list')

    def get_queryset(self):
        """
        Ограничивает доступ только к заявкам текущего пользователя.
        
        Returns:
            QuerySet: Отфильтрованный QuerySet заявок пользователя.
        """
        return Application.objects.filter(user=self.request.user)


class ApplicationDeleteView(LoginRequiredMixin, DeleteView):
    """
    Удаление заявки на работу.
    
    Отображает страницу подтверждения удаления.
    Позволяет удалять только заявки текущего пользователя.
    
    Attributes:
        model: Модель Application.
        template_name (str): Путь к шаблону подтверждения.
        success_url (str): URL для перенаправления после удаления.
    """
    
    model = Application
    template_name = 'tracker/application_confirm_delete.html'
    success_url = reverse_lazy('tracker:application_list')

    def get_queryset(self):
        """
        Ограничивает доступ только к заявкам текущего пользователя.
        
        Returns:
            QuerySet: Отфильтрованный QuerySet заявок пользователя.
        """
        return Application.objects.filter(user=self.request.user)


class CompanyCreateView(LoginRequiredMixin, CreateView):
    """
    Создание новой компании.
    
    После создания компании перенаправляет на страницу
    создания заявки, чтобы пользователь мог сразу
    использовать созданную компанию.
    
    Attributes:
        model: Модель Company.
        form_class: Класс формы CompanyForm.
        template_name (str): Путь к шаблону формы.
        success_url (str): URL для перенаправления после создания.
    """
    
    model = Company
    form_class = CompanyForm
    template_name = 'tracker/company_form.html'
    success_url = reverse_lazy('tracker:application_create')


class RegisterView(CreateView):
    """
    Регистрация нового пользователя.
    
    После успешной регистрации автоматически выполняет
    вход пользователя в систему и перенаправляет на главную.
    
    Note:
        Этот view НЕ требует аутентификации (доступен анонимам).
    
    Attributes:
        form_class: Класс формы RegisterForm (расширенный UserCreationForm).
        template_name (str): Путь к шаблону регистрации.
        success_url (str): URL для перенаправления после регистрации.
    """
    
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('tracker:home')

    def form_valid(self, form) -> HttpResponse:
        """
        Создаёт пользователя и автоматически выполняет вход.
        
        Args:
            form: Валидная форма RegisterForm.
            
        Returns:
            HttpResponse: Перенаправление на success_url.
        """
        response = super().form_valid(form)
        login(self.request, self.object)
        return response