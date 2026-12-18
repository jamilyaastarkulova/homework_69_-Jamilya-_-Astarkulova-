from django.urls import path
from webapp.views import Add, Subtract, Multiply, Divide

urlpatterns = [
    path('article/add/', Add.as_view(), name='add'),
    path('article/subtract/', Subtract.as_view(), name='subtract'),
    path('article/multiply/', Multiply.as_view(), name='multiply'),
    path('article/divide/', Divide.as_view(), name='divide'),
]