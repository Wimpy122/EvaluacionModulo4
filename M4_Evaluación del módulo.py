import os

class Libro:
    def __init__(self, titulo, autor, anio):
        self.Titulo = titulo  
        self.Autor = autor
        self.AnioPub = anio
        self.Estado = "Disponible"

    def get_titulo(self):
        return self.Titulo
    
    def set_titulo(self, nuevo):
        self.Titulo = nuevo
        return
        
    def get_autor(self):
        return self.Autor
    
    def set_autor(self, nuevo):
        self.Autor = nuevo
        return

    def get_Anio(self):
        return self.AnioPub
    
    def set_Anio(self, nuevo):
        self.AnioPub = nuevo
        return
    
    def get_estado(self):
        return self.Estado
    
    def set_estado(self, nuevo_estado):
        self.Estado = nuevo_estado
        return
    
    def __str__(self):
        return f"Titulo: {self.Titulo}, Autor: {self.Autor}, Anio: {self.AnioPub}, Estado: {self.Estado}"

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato):
        super().__init__(titulo, autor, anio)
        self.Formato = formato
        
    def get_formato(self):
        return self.Formato
    
    def set_formato(self, nuevo_formato):
        self.Formato = nuevo_formato
        return
        
    def __str__(self):
        return f"Titulo: {self.Titulo}, Autor: {self.Autor}, Anio: {self.AnioPub}, Formato: {self.Formato}, Estado: {self.Estado}"

class Biblioteca:
    def __init__(self):
        self.libros = []
        self.cargar_libros()
    
    def cargar_libros(self):
        try:
            if os.path.exists("biblioteca.txt"):
                with open("biblioteca.txt", "r") as archivo:
                    lineas = archivo.readlines()
                    for linea in lineas:
                        datos = linea.strip().split(", ")
                        if len(datos) >= 4:
                            # Extraer los valores de cada campo
                            titulo = datos[0].split(": ")[1]
                            autor = datos[1].split(": ")[1]
                            anio = datos[2].split(": ")[1]
                            
                            # Verificar si es un libro digital (tiene formato)
                            if len(datos) > 4 and "Formato" in datos[3]:
                                formato = datos[3].split(": ")[1]
                                estado = datos[4].split(": ")[1]
                                libro = LibroDigital(titulo, autor, anio, formato)
                            else:
                                estado = datos[3].split(": ")[1]
                                libro = Libro(titulo, autor, anio)
                            
                            libro.set_estado(estado)
                            self.libros.append(libro)
        except Exception as e:
            print(f"Error al cargar libros: {e}")
    
    def guardar_libros(self):
        try:
            with open("biblioteca.txt", "w") as archivo:
                for libro in self.libros:
                    archivo.write(f"{libro.__str__()}\n")
        except Exception as e:
            print(f"Error al guardar libros: {e}")
    
    def AgregarLibro(self):
        try:
            tipo = input("¿Es un libro digital? (s/n): ").lower()
            nombre = input("Ingrese el titulo: ")
            autor = input("Ingrese el autor: ")
            anio = input("Ingrese el Año: ")
            
            if tipo == 's':
                formato = input("Ingrese el formato (PDF, ePub, etc.): ")
                libro = LibroDigital(nombre, autor, anio, formato)
            else:
                libro = Libro(nombre, autor, anio)
                
            self.libros.append(libro)
            self.guardar_libros()
            print("Libro agregado exitosamente.")
        except Exception as e:
            print(f"Error al agregar libro: {e}")

    def EliminarLibro(self):
        try:
            titulo = input("Ingrese el título del libro a eliminar: ")
            encontrado = False
            
            for libro in self.libros:
                if libro.get_titulo().lower() == titulo.lower():
                    self.libros.remove(libro)
                    encontrado = True
                    break
            
            if encontrado:
                self.guardar_libros()
                print("Libro eliminado exitosamente.")
            else:
                raise Exception("Libro no encontrado")
                
        except Exception as e:
            print(f"Error al eliminar libro: {e}")

    def ListarLibros(self):
        if not self.libros:
            print("No hay libros en la biblioteca.")
            return
            
        print("\n--- Lista de Libros ---")
        for i, libro in enumerate(self.libros, 1):
            print(f"{i}. {libro.__str__()}")

    def BuscarLibro(self):
        try:
            criterio = input("Buscar por (1) Título, (2) Autor: ")
            termino = input("Ingrese el término de búsqueda: ")
            resultados = []
            
            if criterio == "1":
                resultados = [libro for libro in self.libros if termino.lower() in libro.get_titulo().lower()]
            elif criterio == "2":
                resultados = [libro for libro in self.libros if termino.lower() in libro.get_autor().lower()]
            else:
                print("Opción no válida.")
                return
                
            if resultados:
                print("\n--- Resultados de la búsqueda ---")
                for i, libro in enumerate(resultados, 1):
                    print(f"{i}. {libro.__str__()}")
            else:
                print("No se encontraron libros que coincidan con la búsqueda.")
                
        except Exception as e:
            print(f"Error al buscar libro: {e}")

    def TomarLibro(self):
        try:
            titulo = input("Ingrese el título del libro a tomar prestado: ")
            encontrado = False
            
            for libro in self.libros:
                if libro.get_titulo().lower() == titulo.lower():
                    if libro.get_estado() == "Disponible":
                        libro.set_estado("Prestado")
                        encontrado = True
                        self.guardar_libros()
                        print("Libro marcado como prestado.")
                    else:
                        raise Exception("El libro ya está prestado.")
                    break
            
            if not encontrado:
                raise Exception("Libro no encontrado")
                
        except Exception as e:
            print(f"Error al tomar libro: {e}")

    def DevolverLibro(self):
        try:
            titulo = input("Ingrese el título del libro a devolver: ")
            encontrado = False
            
            for libro in self.libros:
                if libro.get_titulo().lower() == titulo.lower():
                    if libro.get_estado() == "Prestado":
                        libro.set_estado("Disponible")
                        encontrado = True
                        self.guardar_libros()
                        print("Libro devuelto exitosamente.")
                    else:
                        raise Exception("El libro no estaba prestado.")
                    break
            
            if not encontrado:
                raise Exception("Libro no encontrado")
                
        except Exception as e:
            print(f"Error al devolver libro: {e}")

# Programa principal
def main():
    biblioteca = Biblioteca()
    flag = True

    while flag:
        print("\n--- Gestor de Biblioteca ---")
        print("1. Agregar libro")
        print("2. Eliminar libro")
        print("3. Ver todos los libros")
        print("4. Buscar libro")
        print("5. Marcar libro como prestado")
        print("6. Devolver libro")
        print("7. Salir")
        
        try:
            opcion = input("Elige una opción: ")
            
            if opcion == "1":
                biblioteca.AgregarLibro()
            elif opcion == "2":
                biblioteca.EliminarLibro()
            elif opcion == "3":
                biblioteca.ListarLibros()
            elif opcion == "4":
                biblioteca.BuscarLibro()
            elif opcion == "5":   
                biblioteca.TomarLibro()
            elif opcion == "6":
                biblioteca.DevolverLibro()
            elif opcion == "7":
                biblioteca.guardar_libros()
                flag = False
                print("¡Hasta luego!")
            else:
                print("Opción no válida")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()