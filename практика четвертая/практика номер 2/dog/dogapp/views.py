from django.shortcuts import render

# dogapp/views.py
import requests
from django.shortcuts import render

# Базовый URL для Dog API
DOG_API_BASE = "https://dog.ceo/api"


def breeds_list(request):
    """
    Представление для получения и отображения списка всех пород собак.
    """
    try:
        response = requests.get(f"{DOG_API_BASE}/breeds/list/all")
        response.raise_for_status()  # Проверка на ошибки HTTP
        data = response.json()

        # API возвращает словарь, где ключи — это породы
        breeds = list(data.get('message', {}).keys())

        # Формируем нумерованный список для удобства
        numbered_breeds = [f"{i + 1}. {breed}" for i, breed in enumerate(breeds)]

    except requests.RequestException as e:
        # В случае ошибки передаем сообщение в шаблон
        numbered_breeds = [f"Ошибка при получении данных: {e}"]

    context = {
        'breeds': numbered_breeds,
    }
    return render(request, 'dogapp/breeds.html', context)


def dog_images(request):
    """
    Представление для получения изображений собак по выбранным породам.
    """
    images = []
    error_message = None

    # Получаем строку с породами из GET-параметра (например, "african,chow,dingo")
    breeds_input = request.GET.get('breeds', '')

    if breeds_input:
        # Разбиваем строку по запятой, убираем лишние пробелы
        breed_list = [breed.strip().lower() for breed in breeds_input.split(',') if breed.strip()]

        for breed in breed_list:
            try:
                # Запрашиваем 3 случайных изображения для каждой породы
                # (можно изменить количество, например, на 1)
                url = f"{DOG_API_BASE}/breed/{breed}/images/random/3"
                response = requests.get(url)

                if response.status_code == 200:
                    data = response.json()
                    # API возвращает список URL изображений в поле 'message'
                    images.extend(data.get('message', []))
                else:
                    # Если порода не найдена или произошла ошибка, добавляем сообщение
                    error_message = f"Не удалось найти изображения для породы '{breed}'."

            except requests.RequestException:
                error_message = "Произошла ошибка при запросе к Dog API."

    context = {
        'images': images,
        'error_message': error_message,
        'input_breeds': breeds_input,  # Передаем обратно для сохранения в поле ввода
    }
    return render(request, 'dogapp/images.html', context)