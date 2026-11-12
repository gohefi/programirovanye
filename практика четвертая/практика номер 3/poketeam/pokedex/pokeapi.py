# pokedex/pokeapi.py
import requests

POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"


def fetch_pokemon_data(pokemon_name):
    try:
        response = requests.get(f"{POKEAPI_URL}{pokemon_name.lower()}")
        response.raise_for_status()
        data = response.json()

        # Извлекаем нужные нам данные
        extracted_data = {
            'name': data['name'],
            'pokeapi_id': data['id'],
            'height': data['height'],
            'weight': data['weight'],
            'types': [t['type']['name'] for t in data['types']],
            'stats': {s['stat']['name']: s['base_stat'] for s in data['stats']},
            'sprite_url': data['sprites']['front_default']
        }
        return extracted_data
    except requests.exceptions.HTTPError:

        return None
    except requests.exceptions.RequestException:
        return None