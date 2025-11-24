from django.urls import path
from . import views

urlpatterns = [
    path('', views.gacha_page, name='gacha'),
    path('api/roll/', views.roll_card, name='gacha_roll'),
]