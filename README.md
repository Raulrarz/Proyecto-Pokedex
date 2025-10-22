"Pokedex en Python"


Este proyecto permite consultar información detallada de cualquier Pokémon utilizando la API pública de [PokeAPI](https://pokeapi.co/).  
El usuario ingresa el nombre de un Pokémon y el programa muestra:

Imagen del Pokémon 
Tipos (agua, fuego, planta, etc.)  
Estadísticas (HP, ataque, defensa, etc.)  
Habilidades  
Movimientos  
Peso y altura  

Además, guarda **toda la información y la imagen** en una carpeta local llamada **`Pokedex/`**, dentro de archivos JSON y PNG.

Requisitos e instalación

### 1. Tener instalado Python
Asegúrate de tener **Python 3.8 o superior** instalado.  


 #Instala las librerias que necesitaras:
(Abre la terminal)
pip install requests pillow matplotlib

requests sirve para conectar con las API
pillow  sirve para manejar y guardar imagenes
matplotlib para mostrar imágenes (opcional, en tu caso se usa junto con PIL).
 ##################################################################################


#Uso del programa 

Abre la terminal en cuarquier programa interprente de python
Ejecuta el archivo:

python Pokedex.py

Escribe el nombre de un Pokémon (por ejemplo: pikachu, bulbasaur, charizard, etc.).

El programa mostrará la información y abrirá una imagen del Pokémon.

Se guardarán los datos en la carpeta Pokedex/

