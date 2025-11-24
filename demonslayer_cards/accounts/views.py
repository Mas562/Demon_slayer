from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegistrationForm
from django.contrib.auth.decorators import login_required
from cards.models import Card
from .models import UserCard


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('profile')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    # Получаем все существующие карты
    all_cards = Card.objects.all()
    # Получаем ID карт, которые есть у пользователя
    user_card_ids = UserCard.objects.filter(user=request.user).values_list('card_id', flat=True)

    collection = []
    for card in all_cards:
        collection.append({
            'card': card,
            'is_owned': card.id in user_card_ids
        })

    context = {
        'collection': collection,
        'total_cards_count': all_cards.count(),
    }
    return render(request, 'accounts/profile.html', context)