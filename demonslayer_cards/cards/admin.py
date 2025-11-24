from django.contrib import admin
from .models import Card

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ('name', 'rarity', 'id') # Что показывать в списке
    list_filter = ('rarity',)               # Фильтр справа (удобно искать)
    search_fields = ('name',)               # Поиск по имени