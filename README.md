
# Sistema de Gestión de Biblioteca

Un sistema completo para gestionar libros en una biblioteca, diseñado para facilitar la administración de colecciones de libros mediante una interfaz de consola intuitiva.

## Descripción
Este proyecto es una aplicación de consola desarrollada en Python que permite gestionar una colección de libros en una biblioteca. Incluye las siguientes funcionalidades:

- **Agregar libros**: Permite añadir nuevos libros a la colección.
- **Mostrar libros**: Muestra todos los libros disponibles en la biblioteca.
- **Filtrar libros**: Filtra libros por género para facilitar la búsqueda.
- **Modificar libros**: Actualiza la información de los libros existentes.
- **Eliminar libros**: Elimina libros de la colección.
- **Ordenar libros**: Ordena los libros por título o autor.
- **Mostrar estadísticas**: Proporciona estadísticas sobre la colección de libros.
- **Lectura recursiva de archivos CSV**: Busca y lee archivos CSV en toda la estructura de carpetas.

El sistema está diseñado para ser fácil de usar y extensible, ideal para pequeñas bibliotecas o colecciones personales.

## Requisitos
- **Python 3.10 o superior**
- Archivos CSV con la estructura adecuada para almacenar los libros

## Estructura del Proyecto
```
.
├── main_biblioteca.py  # Menú principal y lógica de interacción con el usuario
└── funciones.py        # Funciones para gestionar libros y leer archivos CSV
```

## Instalación
1. Clona este repositorio o descarga los archivos en tu máquina local.
2. Asegúrate de tener instalado **Python 3.10 o superior**. Puedes verificar tu versión de Python con el siguiente comando:
   ```bash
   python --version
   ```
3. Ejecuta el archivo `main_biblioteca.py` desde la terminal:
   ```bash
   python main_biblioteca.py
   ```

## Uso
1. Al ejecutar el programa, se mostrará un menú principal con las siguientes opciones:
   ```
   SISTEMA DE GESTIÓN DE BIBLIOTECA
   ==================================================
   1. Agregar libro
   2. Mostrar todos los libros
   3. Filtrar libros por género
   4. Modificar libro
   5. Eliminar libro
   6. Ordenar libros
   7. Mostrar estadísticas
   8. Salir
   ```
2. Selecciona una opción ingresando el número correspondiente y sigue las instrucciones en pantalla.

## Ejemplo de Archivo CSV
El archivo CSV debe tener la siguiente estructura (sin encabezados):
```csv
título,autor,género,año
El Quijote,Miguel de Cervantes,Novela,1605
Cien años de soledad,Gabriel García Márquez,Novela,1967
```

## Ejemplo de Uso
1. **Agregar un libro**: Selecciona la opción 1 e ingresa los detalles del libro.
2. **Mostrar todos los libros**: Selecciona la opción 2 para ver la lista completa de libros.
3. **Filtrar libros por género**: Selecciona la opción 3 e ingresa el género deseado.
4. **Modificar un libro**: Selecciona la opción 4, busca el libro por título y actualiza la información.
5. **Eliminar un libro**: Selecciona la opción 5, busca el libro por título y confima la eliminación.
6. **Ordenar libros**: Selecciona la opción 6 y elige el criterio de ordenamiento (título o autor).
7. **Mostrar estadísticas**: Selecciona la opción 7 para ver estadísticas de la colección.

## Licencia
Este proyecto es de código abierto y está disponible para su uso y modificación bajo los términos de la licencia MIT.
