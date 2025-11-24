from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from cards.models import Card


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    def __str__(self):
        return f"Профиль {self.user.username}"

    @property
    def total_unique_cards(self):
        return UserCard.objects.filter(user=self.user).values('card').distinct().count()

    @property
    def total_opened_packs(self):
        return UserCard.objects.filter(user=self.user).count()


class UserCard(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_cards')
    card = models.ForeignKey(Card, on_delete=models.CASCADE)
    obtained_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} получил {self.card.name}"


# Сигнал для автоматического создания профиля при регистрации
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)