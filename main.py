from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.biblioteca_servicio import BibliotecaServicio


def ejecutar_menu():
    servicio = BibliotecaServicio()

    # Datos de prueba iniciales para que veas que funciona
    servicio.añadir_libro(Libro("Don Quijote", "Cervantes", "Clasico", "999"))
    servicio.registrar_usuario(Usuario("Orlando Narvaez", "U1"))

    while True:
        print("\n--- GESTIÓN DE BIBLIOTECA DIGITAL ---")
        print("1. Añadir Libro\n2. Prestar Libro\n3. Devolver Libro")
        print("4. Buscar Libro\n5. Listar libros prestados\n6. Salir")

        op = input("Seleccione una opción: ")

        if op == "1":
            l = Libro(input("Título: "), input("Autor: "), input("Categoría: "), input("ISBN: "))
            print("Éxito" if servicio.añadir_libro(l) else "Error: ISBN duplicado")

        elif op == "2":
            if servicio.prestar_libro(input("ISBN: "), input("ID Usuario: ")):
                print("Préstamo realizado.")
            else:
                print("Error: Libro o Usuario no encontrado.")

        elif op == "3":
            if servicio.devolver_libro(input("ISBN: "), input("ID Usuario: ")):
                print("Devolución completada.")
            else:
                print("Error en los datos.")

        elif op == "4":
            c = input("Criterio (titulo/autor/categoria): ")
            v = input("Buscar: ")
            for libro in servicio.buscar_libros(c, v):
                print(libro)

        elif op == "5":
            id_u = input("ID Usuario: ")
            for libro in servicio.listar_prestados(id_u):
                print(libro)

        elif op == "6":
            print("Cerrando sistema...")
            break


if _name_ == "_main_":
    ejecutar_menu()