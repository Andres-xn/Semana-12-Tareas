# ==========================================
# SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL
# ==========================================

# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Se usa una tupla para almacenar título y autor
        # porque son datos inmutables una vez creado el libro
        self.info_principal = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn
        self.prestado = False

    def obtener_titulo(self):
        return self.info_principal[0]

    def obtener_autor(self):
        return self.info_principal[1]

    def __str__(self):
        estado = "Prestado" if self.prestado else "Disponible"
        return f"Título: {self.obtener_titulo()}, Autor: {self.obtener_autor()}, Categoría: {self.categoria}, ISBN: {self.isbn}, Estado: {estado}"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista para gestionar libros prestados

    def prestar_libro(self, isbn):
        self.libros_prestados.append(isbn)

    def devolver_libro(self, isbn):
        if isbn in self.libros_prestados:
            self.libros_prestados.remove(isbn)

    def listar_libros_prestados(self):
        return self.libros_prestados

    def __str__(self):
        return f"Usuario: {self.nombre}, ID: {self.id_usuario}, Libros prestados: {self.libros_prestados}"


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        # Diccionario para almacenar libros por ISBN
        self.libros = {}
        # Diccionario para almacenar usuarios por ID
        self.usuarios = {}
        # Conjunto para asegurar IDs únicos
        self.ids_usuarios = set()
        # Historial de préstamos
        self.historial_prestamos = []

    # -----------------------------
    # Gestión de libros
    # -----------------------------
    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            print(f"Ya existe un libro con ISBN {libro.isbn}.")
        else:
            self.libros[libro.isbn] = libro
            print(f"Libro '{libro.obtener_titulo()}' agregado correctamente.")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            if self.libros[isbn].prestado:
                print("No se puede eliminar un libro que está prestado.")
            else:
                titulo = self.libros[isbn].obtener_titulo()
                del self.libros[isbn]
                print(f"Libro '{titulo}' eliminado correctamente.")
        else:
            print("No existe un libro con ese ISBN.")

    # -----------------------------
    # Gestión de usuarios
    # -----------------------------
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print(f"El ID de usuario {usuario.id_usuario} ya está registrado.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print(f"Usuario '{usuario.nombre}' registrado correctamente.")

    def dar_baja_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            if len(self.usuarios[id_usuario].libros_prestados) > 0:
                print("No se puede dar de baja al usuario porque tiene libros prestados.")
            else:
                nombre = self.usuarios[id_usuario].nombre
                del self.usuarios[id_usuario]
                self.ids_usuarios.remove(id_usuario)
                print(f"Usuario '{nombre}' dado de baja correctamente.")
        else:
            print("No existe un usuario con ese ID.")

    # -----------------------------
    # Préstamos y devoluciones
    # -----------------------------
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("Usuario no encontrado.")
            return

        if isbn not in self.libros:
            print("Libro no encontrado.")
            return

        libro = self.libros[isbn]
        usuario = self.usuarios[id_usuario]

        if libro.prestado:
            print(f"El libro '{libro.obtener_titulo()}' ya está prestado.")
        else:
            libro.prestado = True
            usuario.prestar_libro(isbn)
            self.historial_prestamos.append((id_usuario, isbn, "Préstamo"))
            print(f"Libro '{libro.obtener_titulo()}' prestado a {usuario.nombre}.")

    def devolver_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("Usuario no encontrado.")
            return

        if isbn not in self.libros:
            print("Libro no encontrado.")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros[isbn]

        if isbn in usuario.libros_prestados:
            libro.prestado = False
            usuario.devolver_libro(isbn)
            self.historial_prestamos.append((id_usuario, isbn, "Devolución"))
            print(f"Libro '{libro.obtener_titulo()}' devuelto correctamente por {usuario.nombre}.")
        else:
            print(f"El usuario {usuario.nombre} no tiene prestado ese libro.")

    # -----------------------------
    # Búsquedas
    # -----------------------------
    def buscar_por_titulo(self, titulo):
        resultados = []
        for libro in self.libros.values():
            if titulo.lower() in libro.obtener_titulo().lower():
                resultados.append(libro)
        return resultados

    def buscar_por_autor(self, autor):
        resultados = []
        for libro in self.libros.values():
            if autor.lower() in libro.obtener_autor().lower():
                resultados.append(libro)
        return resultados

    def buscar_por_categoria(self, categoria):
        resultados = []
        for libro in self.libros.values():
            if categoria.lower() in libro.categoria.lower():
                resultados.append(libro)
        return resultados

    # -----------------------------
    # Listar libros prestados
    # -----------------------------
    def listar_libros_prestados_usuario(self, id_usuario):
        if id_usuario not in self.usuarios:
            print("Usuario no encontrado.")
            return []

        usuario = self.usuarios[id_usuario]
        libros_prestados = []

        for isbn in usuario.libros_prestados:
            if isbn in self.libros:
                libros_prestados.append(self.libros[isbn])

        return libros_prestados

    # -----------------------------
    # Mostrar historial
    # -----------------------------
    def mostrar_historial(self):
        if not self.historial_prestamos:
            print("No hay historial de préstamos.")
        else:
            print("\n=== HISTORIAL DE PRÉSTAMOS ===")
            for registro in self.historial_prestamos:
                print(f"Usuario ID: {registro[0]}, ISBN: {registro[1]}, Acción: {registro[2]}")


# ==========================================
# PRUEBAS DEL SISTEMA
# ==========================================
if __name__ == "__main__":
    biblioteca = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "Novela", "ISBN001")
    libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", "Clásico", "ISBN002")
    libro3 = Libro("Python para principiantes", "John Smith", "Tecnología", "ISBN003")

    # Agregar libros
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    print("\n")

    # Crear usuarios
    usuario1 = Usuario("Andrés", "U001")
    usuario2 = Usuario("María", "U002")

    # Registrar usuarios
    biblioteca.registrar_usuario(usuario1)
    biblioteca.registrar_usuario(usuario2)

    print("\n")

    # Prestar libros
    biblioteca.prestar_libro("U001", "ISBN001")
    biblioteca.prestar_libro("U002", "ISBN003")

    print("\n")

    # Listar libros prestados de un usuario
    print("Libros prestados a Andrés:")
    libros_andres = biblioteca.listar_libros_prestados_usuario("U001")
    for libro in libros_andres:
        print(libro)

    print("\n")

    # Buscar libros por categoría
    print("Búsqueda por categoría 'Tecnología':")
    resultados = biblioteca.buscar_por_categoria("Tecnología")
    for libro in resultados:
        print(libro)

    print("\n")

    # Devolver libro
    biblioteca.devolver_libro("U001", "ISBN001")

    print("\n")

    # Mostrar historial
    biblioteca.mostrar_historial()

    print("\n")

    # Dar de baja usuario
    biblioteca.dar_baja_usuario("U001")

    print("\n")

    # Quitar libro
    biblioteca.quitar_libro("ISBN002")