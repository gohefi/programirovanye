# pokedex/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Pokemon
from .forms import AddPokemonForm
from .pokeapi import fetch_pokemon_data
from django.db import IntegrityError


@login_required
def pokemon_list(request):
    """Отображает список покемонов в команде пользователя."""
    team = Pokemon.objects.filter(user=request.user)
    form = AddPokemonForm()
    return render(request, 'pokedex/pokemon_list.html', {'team': team, 'form': form})


@login_required
def add_pokemon(request):
    """Обрабатывает добавление нового покемона."""
    if request.method == 'POST':
        form = AddPokemonForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name'].lower()

            # Проверяем, нет ли уже такого покемона в команде
            if Pokemon.objects.filter(user=request.user, name=name).exists():
                messages.warning(request, f'Покемон {name} уже есть в вашей команде!')
                return redirect('pokemon_list')

            # Получаем данные из API
            pokemon_data = fetch_pokemon_data(name)
            if pokemon_data:
                try:
                    Pokemon.objects.create(user=request.user, **pokemon_data)
                    messages.success(request, f'Покемон {name} успешно добавлен!')
                except IntegrityError:
                    messages.error(request, 'Произошла ошибка при добавлении покемона.')
            else:
                messages.error(request, f'Покемон с именем "{name}" не найден в PokeAPI.')
    return redirect('pokemon_list')


@login_required
def remove_pokemon(request, pokemon_id):
    """Удаляет покемона из команды."""
    pokemon = get_object_or_404(Pokemon, id=pokemon_id, user=request.user)
    pokemon.delete()
    messages.success(request, f'Покемон {pokemon.name} удален из команды.')
    return redirect('pokemon_list')


@login_required
def pokemon_detail(request, pokemon_id):
    """Показывает подробную информацию о покемоне."""
    pokemon = get_object_or_404(Pokemon, id=pokemon_id, user=request.user)
    return render(request, 'pokedex/pokemon_detail.html', {'pokemon': pokemon})


@login_required
def search_pokemon(request):
    """Ищет покемона по имени в команде пользователя."""
    query = request.GET.get('q', '')
    results = Pokemon.objects.filter(user=request.user, name__icontains=query) if query else []
    return render(request, 'pokedex/search_results.html', {'results': results, 'query': query})


@login_required
def battle(request):
    """Симуляция тренировочного боя между двумя покемонами."""
    team = Pokemon.objects.filter(user=request.user)
    if len(team) < 2:
        messages.error(request, "Для боя нужно как минимум два покемона в команде.")
        return redirect('pokemon_list')

    if request.method == 'POST':
        p1_id = request.POST.get('pokemon1')
        p2_id = request.POST.get('pokemon2')
        if p1_id and p2_id and p1_id != p2_id:
            p1 = get_object_or_404(Pokemon, id=p1_id, user=request.user)
            p2 = get_object_or_404(Pokemon, id=p2_id, user=request.user)

            # Простая логика боя на основе статистик
            # Сравниваем сумму атаки и защиты
            p1_power = p1.stats.get('attack', 0) + p1.stats.get('special-attack', 0)
            p2_power = p2.stats.get('attack', 0) + p2.stats.get('special-attack', 0)
            p1_defense = p1.stats.get('defense', 0) + p1.stats.get('special-defense', 0)
            p2_defense = p2.stats.get('defense', 0) + p2.stats.get('special-defense', 0)

            p1_score = p1_power - p2_defense
            p2_score = p2_power - p1_defense

            if p1_score > p2_score:
                winner = p1
                loser = p2
            elif p2_score > p1_score:
                winner = p2
                loser = p1
            else:
                winner = None
                loser = None

            context = {
                'p1': p1, 'p2': p2,
                'winner': winner, 'loser': loser,
                'p1_score': p1_score, 'p2_score': p2_score
            }
            return render(request, 'pokedex/battle_result.html', context)
        else:
            messages.error(request, "Выберите двух разных покемонов.")

    return render(request, 'pokedex/battle.html', {'team': team})