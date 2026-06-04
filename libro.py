# Clase Libro
class Libro:
    # Constructor con atributos
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.leido = False
    
    # Método 1: mostrar información del libro
    def mostrar_info(self):
        print(f"📖 Título: {self.titulo}")
        print(f"✍️ Autor: {self.autor}")
        print(f"📄 Páginas: {self.paginas}")
        estado = "Leído" if self.leido else "No leído aún"
        print(f"📌 Estado: {estado}")
        print("-" * 30)
    
    # Método 2: marcar como leído
    def marcar_leido(self):
        self.leido = True
        print(f"\n✅ El libro '{self.titulo}' ha sido marcado como leído.")

libros = []

while True:
    print("=== GESTIÓN DE LIBROS ===")
    print("1. Agregar nuevo libro")
    print("2. Mostrar información de los libros")
    print("3. Marcar libro como leído")
    print("4. Salir")
    
    opcion = input("Seleccione la opción: ")
    
    if opcion == "1":
        titulo = input("\nIngrese el título del libro: ")
        autor = input("Ingrese el autor del libro: ")
        paginas = int(input("Ingrese el número de páginas: "))
        nuevo_libro = Libro(titulo, autor, paginas)
        libros.append(nuevo_libro)
        print(f"\n📚 El libro '{titulo}' ha sido agregado.")
    elif opcion == "2":
        if not libros:
            print("\nNo hay libros registrados.")
        else:
            print("\n=== INFORMACIÓN DE LOS LIBROS ===\n")
            for libro in libros:
                libro.mostrar_info()
    elif opcion == "3":
        if not libros:
            print("\nNo hay libros registrados.")
            continue
        titulo_marcar = input("\nIngrese el título del libro que desea marcar como leído: ")
        encontrado = False
        for libro in libros:
            if libro.titulo.lower() == titulo_marcar.lower():
                libro.marcar_leido()
                encontrado = True
                break
        if not encontrado:
            print(f"\n❌ No se encontró el libro '{titulo_marcar}'.")
    elif opcion == "4":
        print("\n¡Regresa pronto a este tu sistema...!\n")
        break
    else:
        print("\nOpción no válida. Por favor, intente nuevamente.")
    input("\nPresione Enter para continuar...\n")