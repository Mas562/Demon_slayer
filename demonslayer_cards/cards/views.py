from django.shortcuts import render
from .models import Card

def index(request):
    cards = Card.objects.all().order_by('-rarity', 'name')
    return render(request, 'cards/index.html', {'cards': cards})