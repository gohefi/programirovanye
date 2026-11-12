# pokedex/forms.py
from django import forms

class AddPokemonForm(forms.Form):
    name = forms.CharField(
        label='Имя покемона',
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Например, pikachu'})
    )