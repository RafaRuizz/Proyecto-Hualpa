# main.py
from utilidades.funciones import (
    agregar_libro,
    mostrar_libros,
    filtrar_libros,
    modificar_libro,
    eliminar_libro,
    ordenar_libros,
    mostrar_estadisticas
)


def menu_principal():
    """Menú principal del sistema con match-case"""
    while True:
        print("\n" + "="*50)
        print("SISTEMA DE GESTIÓN DE BIBLIOTECA")
        print("="*50)
        print("1. Agregar libro")
        print("2. Mostrar todos los libros")
        print("3. Filtrar libros por género")
        print("4. Modificar libro")
        print("5. Eliminar libro")
        print("6. Ordenar libros")
        print("7. Estadísticas")
        print("8. Salir")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        match opcion:
            case '1':
                agregar_libro()
            case '2':
                mostrar_libros()
            case '3':
                filtrar_libros()
            case '4':
                modificar_libro()
            case '5':
                eliminar_libro()
            case '6':
                ordenar_libros()
            case '7':
                mostrar_estadisticas()
            case '8':
                print("\n¡Hasta luego!")
                break
            case _:
                print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
