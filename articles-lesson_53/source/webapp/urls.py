from django.urls import path
from webapp.views import index_view, article_create_view, article_view

urlpatterns = [
    path('', index_view, name='article_list'),
    path('article/add/', article_create_view, name='article_create'),
    path('article/subtract/', article_view, name='article_view'),
    path('article/multiply/', article_view, name='article_view'),
    path('article/divide/', article_view, name='article_view'),
]