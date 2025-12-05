from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload/', views.upload_document, name='upload'),
    
    path('document/<int:pk>/', views.document_detail, name='document_detail'),
    
    path('folder/<int:pk>/', views.folder_detail, name='folder_detail'), 
    path('delete/<int:pk>/', views.delete_document, name='delete_document'),
]