#Construiremos una Pokedex obteniendo los datos de  https://pokeapi.co/
#El usuario introduzca el nombre de un Pokémon, si no existe que le mande un mensaje de error.
#Si existe, que muestre una imagen y las estadísticas (peso, tamaño, movimientos, habilidades y tipos).
#Se guardara la información en un archivo JSON, junto con la imagen del Pokémon. dentro de una carpeta llamada Pokedex.


import requests # Librería para hacer peticiones HTTP
import matplotlib.pyplot as plt # Librería para graficar imágenes
from PIL import Image # Librería para manejar imágenes
from urllib.request import urlopen # Función para abrir URLs
import json # Librería para trabajar con archivos JSON
import os # Librería para manejar el sistema de archivos

def obtener_datos_pokemon(nombre_pokemon):
    '''
    Obtiene y muestra los datos de un Pokémon dado su nombre.
    '''
    url = f'https://pokeapi.co/api/v2/pokemon/{nombre_pokemon}' # URL de la API para obtener datos del Pokémon
    respuesta = requests.get(url) # Realiza una petición GET a la URL

    if respuesta.status_code == 200: # Verifica si la petición fue exitosa

        pokemon_data = respuesta.json() # Convierte la respuesta a formato JSON
        nombre = pokemon_data['name'] # Nombre del Pokémon
        print(f'Nombre: {nombre.capitalize()}')

        tipos = [tipo['type']['name'] for tipo in pokemon_data['types']] # Lista de tipos del Pokémon
        print(f'Tipos: {",".join(tipos).capitalize()}')

        print('\nEstadisticas:') # Imprime las estadísticas del Pokémon
        for estadisticas in pokemon_data['stats']: # Recorre cada estadística
            nombre_estadistica = estadisticas['stat']['name'] # Nombre de la estadística
            valor_estadistica = estadisticas['base_stat'] # Valor de la estadística
            print(f' {nombre_estadistica.capitalize()}: {valor_estadistica}') # Imprime el nombre y valor de la estadística

        habilidades = {habilidad['ability']['name'] for habilidad in pokemon_data['abilities']} # Conjunto de habilidades del Pokémon
        print(f'\nHabilidades: {", ".join(habilidades).capitalize()}') # Imprime las habilidades del Pokémon

        print('\nMovimientos: ')
        movimientos = [movimiento['move']['name'] for movimiento in pokemon_data['moves'][:7]] # Lista de movimientos del Pokémon (limitado a los primeros 7)
        print(f'{", ".join(movimientos).capitalize()}')

        peso = pokemon_data['weight'] / 10 # Peso en kg
        print(f'\nPeso: {peso} kg')

        altura = pokemon_data['height'] / 10 # Altura en metros
        print(f'Altura: {altura} m')
        imagen_url = pokemon_data['sprites']['front_default'] # URL de la imagen del Pokémon
        imagen = Image.open(urlopen(imagen_url)) # Abre la imagen desde la URL
        imagen.show() # Muestra la imagen del Pokémon
        guardar_datos_pokemon(nombre, tipos, pokemon_data['stats'], habilidades, movimientos, peso, altura, imagen_url) # Guarda los datos del Pokémon en un archivo JSON
        
    else:
        print('Error: Pokémon no encontrado. Por favor, verifica el nombre e intenta de nuevo.') # Mensaje de error si el Pokémon no es encontrado

def guardar_datos_pokemon(nombre, tipos, estadisticas, habilidades, movimientos, peso, altura, imagen_url): 
    '''
    Guarda los datos del pokemon en una archivo JSON
    Y la imagen en una carpeta llamada Pokedex
    '''
    if not os.path.exists('Pokedex'): # Crea la carpeta si no existe
        os.makedirs('Pokedex') # Crea la carpeta Pokedex

    datos_pokemon = { # Diccionario con los datos del Pokémon
        'nombre': nombre,
        'tipos': tipos,
        'estadisticas': {stat['stat']['name']: stat['base_stat'] for stat in estadisticas},
        'habilidades': list(habilidades),
        'movimientos': movimientos,
        'peso_kg': peso,
        'altura_m': altura,
        'imagen_url': imagen_url
    }

    with open(f'Pokedex/{nombre}.json', 'w') as archivo_json: # Abre el archivo JSON para escribir
        json.dump(datos_pokemon, archivo_json, indent=4) # Guarda los datos en el archivo JSON

    imagen = Image.open(urlopen(imagen_url)) # Abre la imagen desde la URL
    imagen.save(f'Pokedex/{nombre}.png') # Guarda la imagen en la carpeta Pokedex
    print(f'\nDatos de {nombre.capitalize()} guardados en la carpeta Pokedex.')

if __name__ == '__main__':
    nombre_pokemon = input('Introduce el nombre de un Pokémon: ').lower() # Solicita al usuario el nombre del Pokémon
    obtener_datos_pokemon(nombre_pokemon) # Llama a la función para obtener los datos del Pokémon

    