from django.urls import path
from . import views

urlpatterns = [
    path('', views.note_list, name='note_list'),
    path('note/<int:pk>/', views.note_detail, name='note_detail'),
    path('note/<int:note_pk>/rollback/<int:version_pk>/', views.rollback, name='rollback'),
]