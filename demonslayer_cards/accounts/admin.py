from django.contrib import admin
from .models import UserProfile, UserCard

class UserCardInline(admin.TabularInline):
    model = UserCard
    extra = 0 # Не показывать пустые строки

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_opened_packs')

@admin.register(UserCard)
class UserCardAdmin(admin.ModelAdmin):
    list_display = ('user', 'card', 'obtained_date')
    list_filter = ('obtained_date',)