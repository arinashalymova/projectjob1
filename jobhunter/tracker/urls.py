from django.urls import path
from rest_framework.routers import DefaultRouter

from . import views
from .serializers import ApplicationViewSet, CompanyViewSet

app_name = 'tracker'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('applications/', views.ApplicationListView.as_view(), name='application_list'),
    path('applications/create/', views.ApplicationCreateView.as_view(), name='application_create'),
    path('applications/<int:pk>/update/', views.ApplicationUpdateView.as_view(), name='application_update'),
    path('applications/<int:pk>/delete/', views.ApplicationDeleteView.as_view(), name='application_delete'),
    path('companies/create/', views.CompanyCreateView.as_view(), name='company_create'),
    path('register/', views.RegisterView.as_view(), name='register'),
]

router = DefaultRouter()
router.register(r'applications', ApplicationViewSet, basename='api-application')
router.register(r'companies', CompanyViewSet, basename='api-company')