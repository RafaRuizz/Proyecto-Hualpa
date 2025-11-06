# funciones.py
import os
import csv


def leer_archivos_recursivo(ruta_actual):
    """
    Función recursiva que recorre toda la estructura de carpetas
    y lee todos los archivos CSV encontrados.
    """
    lista_libros = []
    
    # Caso base: si la ruta no existe, retornar lista vacía
    if not os.path.exists(ruta_actual):
        return lista_libros
    
    try:
        # Obtener todos los elementos en el directorio actual
        elementos = os.listdir(ruta_actual)
        
        for elemento in elementos:
            ruta_completa = os.path.join(ruta_actual, elemento)
            
            # Caso base: si es un archivo CSV, leerlo
            if os.path.isfile(ruta_completa) and elemento.endswith('.csv'):
                try:
                    with open(ruta_completa, 'r', encoding='utf-8') as archivo:
                        lector = csv.DictReader(archivo)
                        for fila in lector:
                            # Agregar información de jerarquía
                            partes_ruta = ruta_completa.split(os.sep)
                            if len(partes_ruta) >= 3:
                                fila['genero'] = partes_ruta[-3]
                                fila['autor'] = partes_ruta[-2]
                            lista_libros.append(fila)
                except Exception as e:
                    print(f"Error leyendo {ruta_completa}: {e}")
            
            # Paso recursivo: si es un directorio, llamar recursivamente
            elif os.path.isdir(ruta_completa):
                libros_subdirectorio = leer_archivos_recursivo(ruta_completa)
                lista_libros.extend(libros_subdirectorio)
    
    except OSError as e:
        print(f"Error accediendo a {ruta_actual}: {e}")
    
    return lista_libros


def crear_estructura_carpetas(genero, autor):
    """Crea la estructura de carpetas si no existe"""
    ruta = os.path.join('biblioteca', genero, autor)
    
    if not os.path.exists(ruta):
        os.makedirs(ruta)
    
    return ruta


def agregar_libro():
    """Alta de un nuevo libro (CREATE)"""
    print("\n--- Agregar Nuevo Libro ---")
    
    # Pedir datos de jerarquía
    genero = input("Género (ej: Ficcion, Historia, Ciencia): ").strip()
    autor = input("Autor: ").strip()
    
    # Validar que no estén vacíos
    if not genero or not autor:
        print("Error: El género y autor no pueden estar vacíos")
        return
    
    # Pedir datos del libro
    titulo = input("Título del libro: ").strip()
    
    try:
        anio = int(input("Año de publicación: "))
        paginas = int(input("Número de páginas: "))
        
        if anio <= 0 or paginas <= 0:
            print("Error: Año y páginas deben ser mayores a 0")
            return
    except ValueError:
        print("Error: Año y páginas deben ser números enteros")
        return
    
    # Validar título
    if not titulo:
        print("Error: El título no puede estar vacío")
        return
    
    # Crear estructura de carpetas
    ruta = crear_estructura_carpetas(genero, autor)
    archivo_csv = os.path.join(ruta, 'libros.csv')
    
    # Verificar si el archivo existe para escribir encabezados
    archivo_existe = os.path.exists(archivo_csv)
    
    # Guardar en CSV con modo append
    try:
        with open(archivo_csv, 'a', newline='', encoding='utf-8') as archivo:
            campos = ['titulo', 'anio', 'paginas']
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            
            if not archivo_existe:
                escritor.writeheader()
            
            escritor.writerow({
                'titulo': titulo,
                'anio': anio,
                'paginas': paginas
            })
        
        print(f"✓ Libro '{titulo}' agregado exitosamente!")
    except OSError as e:
        print(f"Error al guardar el libro: {e}")


def mostrar_libros():
    """Mostrar todos los libros (READ)"""
    print("\n--- Listado de Libros ---")
    
    libros = leer_archivos_recursivo('biblioteca')
    
    if not libros:
        print("No hay libros registrados")
        return libros
    
    print(f"\nTotal de libros: {len(libros)}\n")
    
    for i, libro in enumerate(libros, 1):
        print(f"{i}. '{libro.get('titulo', 'Sin título')}' - {libro.get('autor', 'Desconocido')} ({libro.get('genero', 'N/A')})")
        print(f"   Año: {libro.get('anio', 'N/A')}, Páginas: {libro.get('paginas', 'N/A')}\n")
    
    return libros


def filtrar_libros():
    """Filtrar libros por género"""
    print("\n--- Filtrar Libros ---")
    
    genero_buscar = input("Ingrese el género a filtrar: ").strip()
    
    libros = leer_archivos_recursivo('biblioteca')
    libros_filtrados = [l for l in libros if l.get('genero', '').lower() == genero_buscar.lower()]
    
    if not libros_filtrados:
        print(f"No se encontraron libros del género '{genero_buscar}'")
        return
    
    print(f"\nLibros del género '{genero_buscar}': {len(libros_filtrados)}\n")
    
    for i, libro in enumerate(libros_filtrados, 1):
        print(f"{i}. '{libro.get('titulo')}' - {libro.get('autor')}")
        print(f"   Año: {libro.get('anio')}, Páginas: {libro.get('paginas')}\n")


def modificar_libro():
    """Modificar un libro existente (UPDATE)"""
    print("\n--- Modificar Libro ---")
    
    libros = leer_archivos_recursivo('biblioteca')
    
    if not libros:
        print("No hay libros para modificar")
        return
    
    # Mostrar libros numerados
    for i, libro in enumerate(libros, 1):
        print(f"{i}. '{libro.get('titulo')}' - {libro.get('autor')} ({libro.get('genero')})")
    
    try:
        seleccion = int(input("\nSeleccione el número del libro a modificar: "))
        
        if seleccion < 1 or seleccion > len(libros):
            print("Número inválido")
            return
        
        libro_seleccionado = libros[seleccion - 1]
        
        print("\n¿Qué desea modificar?")
        print("1. Título")
        print("2. Año")
        print("3. Páginas")
        
        opcion = input("Opción: ").strip()
        
        if opcion == '1':
            nuevo_titulo = input("Nuevo título: ").strip()
            if nuevo_titulo:
                libro_seleccionado['titulo'] = nuevo_titulo
        elif opcion == '2':
            nuevo_anio = int(input("Nuevo año: "))
            if nuevo_anio > 0:
                libro_seleccionado['anio'] = nuevo_anio
        elif opcion == '3':
            nuevas_paginas = int(input("Nuevas páginas: "))
            if nuevas_paginas > 0:
                libro_seleccionado['paginas'] = nuevas_paginas
        else:
            print("Opción inválida")
            return
        
        # Guardar cambios
        ruta_archivo = os.path.join('biblioteca', libro_seleccionado['genero'], 
                                    libro_seleccionado['autor'], 'libros.csv')
        
        # Leer todos los libros de ese archivo específico
        libros_archivo = []
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            libros_archivo = list(lector)
        
        # Actualizar el libro modificado
        for libro in libros_archivo:
            if libro['titulo'] == libro_seleccionado['titulo']:
                libro.update(libro_seleccionado)
        
        # Reescribir el archivo
        with open(ruta_archivo, 'w', newline='', encoding='utf-8') as archivo:
            campos = ['titulo', 'anio', 'paginas']
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(libros_archivo)
        
        print("✓ Libro modificado exitosamente!")
        
    except ValueError:
        print("Error: Ingrese un número válido")
    except OSError as e:
        print(f"Error al modificar: {e}")


def eliminar_libro():
    """Eliminar un libro (DELETE)"""
    print("\n--- Eliminar Libro ---")
    
    libros = leer_archivos_recursivo('biblioteca')
    
    if not libros:
        print("No hay libros para eliminar")
        return
    
    # Mostrar libros numerados
    for i, libro in enumerate(libros, 1):
        print(f"{i}. '{libro.get('titulo')}' - {libro.get('autor')} ({libro.get('genero')})")
    
    try:
        seleccion = int(input("\nSeleccione el número del libro a eliminar: "))
        
        if seleccion < 1 or seleccion > len(libros):
            print("Número inválido")
            return
        
        libro_eliminar = libros[seleccion - 1]
        
        # Confirmar eliminación
        confirmacion = input(f"¿Está seguro de eliminar '{libro_eliminar.get('titulo')}'? (s/n): ")
        
        if confirmacion.lower() != 's':
            print("Eliminación cancelada")
            return
        
        # Leer archivo específico y eliminar el libro
        ruta_archivo = os.path.join('biblioteca', libro_eliminar['genero'], 
                                    libro_eliminar['autor'], 'libros.csv')
        
        libros_archivo = []
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            libros_archivo = [l for l in lector if l['titulo'] != libro_eliminar['titulo']]
        
        # Reescribir archivo sin el libro eliminado
        with open(ruta_archivo, 'w', newline='', encoding='utf-8') as archivo:
            campos = ['titulo', 'anio', 'paginas']
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(libros_archivo)
        
        print("✓ Libro eliminado exitosamente!")
        
    except ValueError:
        print("Error: Ingrese un número válido")
    except FileNotFoundError:
        print("Error: Archivo no encontrado")
    except OSError as e:
        print(f"Error al eliminar: {e}")


def ordenar_libros():
    """Ordenar libros por diferentes criterios"""
    print("\n--- Ordenar Libros ---")
    print("1. Por título")
    print("2. Por año")
    print("3. Por páginas")
    
    opcion = input("Seleccione criterio: ").strip()
    
    libros = leer_archivos_recursivo('biblioteca')
    
    if not libros:
        print("No hay libros para ordenar")
        return
    
    try:
        if opcion == '1':
            libros_ordenados = sorted(libros, key=lambda x: x.get('titulo', ''))
            print("\nLibros ordenados por título:")
        elif opcion == '2':
            libros_ordenados = sorted(libros, key=lambda x: int(x.get('anio', 0)))
            print("\nLibros ordenados por año:")
        elif opcion == '3':
            libros_ordenados = sorted(libros, key=lambda x: int(x.get('paginas', 0)))
            print("\nLibros ordenados por páginas:")
        else:
            print("Opción inválida")
            return
        
        for i, libro in enumerate(libros_ordenados, 1):
            print(f"{i}. '{libro.get('titulo')}' - {libro.get('autor')} - {libro.get('anio')} ({libro.get('paginas')} págs)")
        
    except ValueError as e:
        print(f"Error al ordenar: {e}")


def mostrar_estadisticas():
    """Mostrar estadísticas de la biblioteca"""
    print("\n--- Estadísticas ---")
    
    libros = leer_archivos_recursivo('biblioteca')
    
    if not libros:
        print("No hay libros registrados")
        return
    
    # Total de libros
    total = len(libros)
    print(f"Total de libros: {total}")
    
    # Promedio de páginas
    try:
        paginas_totales = sum(int(l.get('paginas', 0)) for l in libros)
        promedio_paginas = paginas_totales / total
        print(f"Promedio de páginas: {promedio_paginas:.2f}")
    except (ValueError, ZeroDivisionError):
        print("No se puede calcular el promedio de páginas")
    
    # Conteo por género
    generos = {}
    for libro in libros:
        genero = libro.get('genero', 'Sin género')
        generos[genero] = generos.get(genero, 0) + 1
    
    print("\nLibros por género:")
    for genero, cantidad in generos.items():
        print(f"  - {genero}: {cantidad}")