from django.db import models


class Card(models.Model):
    class Rarity(models.TextChoices):
        COMMON = 'COMMON', 'Обычная'
        RARE = 'RARE', 'Редкая'
        ULTRA_RARE = 'ULTRA_RARE', 'Ультра-редкая'

    name = models.CharField("Имя персонажа", max_length=100)
    description = models.TextField("Описание")
    image = models.ImageField("Изображение", upload_to='cards/')
    rarity = models.CharField("Редкость", max_length=20, choices=Rarity.choices, default=Rarity.COMMON)

    def __str__(self):
        return f"{self.name} ({self.get_rarity_display()})"

    class Meta:
        verbose_name = "Карточка"
        verbose_name_plural = "Карточки"