from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from cards.models import Card
from accounts.models import UserCard
import random


@login_required
def gacha_page(request):
    # Для рулетки нам нужны все карты, чтобы показывать "пролетающие" мимо
    all_cards = list(Card.objects.all().values('id', 'name', 'image', 'rarity'))
    return render(request, 'gacha/gacha.html', {'all_cards_json': all_cards})


@login_required
def roll_card(request):
    if request.method == 'POST':
        # 1. Логика вероятностей
        rarities = ['COMMON', 'RARE', 'ULTRA_RARE']
        weights = [70, 25, 5]

        chosen_rarity = random.choices(rarities, weights=weights, k=1)[0]

        # 2. Выбор карты этой редкости
        potential_cards = Card.objects.filter(rarity=chosen_rarity)

        if not potential_cards.exists():
            # Fallback, если карт такой редкости еще нет в БД
            potential_cards = Card.objects.all()

        if not potential_cards.exists():
            return JsonResponse({'error': 'No cards in database'}, status=500)

        won_card = random.choice(potential_cards)

        # 3. Сохранение
        UserCard.objects.create(user=request.user, card=won_card)

        return JsonResponse({
            'id': won_card.id,
            'name': won_card.name,
            'image': won_card.image.url,
            'rarity': won_card.rarity,
            'description': won_card.description
        })
    return JsonResponse({'error': 'Invalid method'}, status=400)