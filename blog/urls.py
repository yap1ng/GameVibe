from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('collections/', views.collections, name='collections'),
    path('about/', views.about, name='about'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),
]
