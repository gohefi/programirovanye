import requests
from django.shortcuts import render

POKEAPI_BASE_URL = "https://pokeapi.co/api/v2"


def pokemon_list(request):
    """
    Получает список первых 20 покемонов и отображает их.
    Также обрабатывает ввод имени покемона из формы.
    """
    list_url = f"{POKEAPI_BASE_URL}/pokemon?limit=20"

    try:
        response = requests.get(list_url)
        response.raise_for_status()
        pokemon_data = response.json()

        pokemon_names = [item['name'] for item in pokemon_data['results']]
    except requests.exceptions.RequestException as e:
        pokemon_names = []
        error_message = f"Не удалось загрузить список покемонов: {e}"
        return render(request, 'pokedex/index.html', {
            'pokemon_names': pokemon_names,
            'error_message': error_message
        })

    searched_pokemon = None
    if request.method == 'POST':
        name_to_search = request.POST.get('pokemon_name', '').strip().lower()

        if name_to_search:
            detail_url = f"{POKEAPI_BASE_URL}/pokemon/{name_to_search}"
            try:
                detail_response = requests.get(detail_url)
                if detail_response.status_code == 404:
                    searched_pokemon = None
                    error_message = f"Покемон с именем '{name_to_search}' не найден."
                else:
                    detail_response.raise_for_status()
                    data = detail_response.json()

                    searched_pokemon = {
                        'name': data['name'].capitalize(),  # Имя
                        'types': [t['type']['name'] for t in data['types']],  # Тип(ы)
                        'weight': data['weight'] / 10.0,  # Вес (API отдает в гектограммах)
                        'height': data['height'] / 10.0,  # Рост (API отдает в дециметрах)
                        'abilities': [a['ability']['name'] for a in data['abilities']],  # Способности
                    }
            except requests.exceptions.RequestException as e:
                error_message = f"Ошибка при получении данных о покемоне: {e}"

    return render(request, 'pokedex/index.html', {
        'pokemon_names': pokemon_names,
        'searched_pokemon': searched_pokemon,
        'error_message': error_message if 'error_message' in locals() else None
    })