from django.urls import path
from . import views

urlpatterns = [
    path('', views.zoznam_kruzkov, name='zoznam_kruzkov'),
    path('pridat/', views.pridat_kruzok, name='pridat_kruzok'),
]