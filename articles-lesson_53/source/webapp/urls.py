from django.urls import path
from webapp.views import Add, Subtract, Multiply, Divide, Index

urlpatterns = [
    path("", Index.as_view(), name="index"),
    path('/add/', Add.as_view(), name='add'),
    path('/subtract/', Subtract.as_view(), name='subtract'),
    path('/multiply/', Multiply.as_view(), name='multiply'),
    path('/divide/', Divide.as_view(), name='divide'),
]