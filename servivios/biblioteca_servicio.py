class BibliotecaServicio:
    def _init_(self):
        # Requisito: Diccionario para libros (Clave: ISBN)
        self.libros = {}
        # Requisito: Set para IDs de usuario únicos
        self.ids_usuarios = set()
        self.usuarios = {} # Diccionario auxiliar para objetos Usuario

    def añadir_libro(self, libro):
        if libro.isbn not in self.libros:
            self.libros[libro.isbn] = libro
            return True
        return False

    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.ids_usuarios:
            self.ids_usuarios.add(usuario.id_usuario)
            self.usuarios[usuario.id_usuario] = usuario
            return True
        return False

    def prestar_libro(self, isbn, id_usuario):
        if isbn in self.libros and id_usuario in self.usuarios:
            libro = self.libros.pop(isbn)
            self.usuarios[id_usuario].libros_prestados.append(libro)
            return True
        return False

    def devolver_libro(self, isbn, id_usuario):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            for i, libro in enumerate(usuario.libros_prestados):
                if libro.isbn == isbn:
                    libro_devuelto = usuario.libros_prestados.pop(i)
                    self.libros[isbn] = libro_devuelto
                    return True
        return False

    def buscar_libros(self, criterio, valor):
        encontrados = []
        valor = valor.lower()
        for libro in self.libros.values():
            if criterio == "titulo" and valor in libro.titulo.lower():
                encontrados.append(libro)
            elif criterio == "autor" and valor in libro.autor.lower():
                encontrados.append(libro)
            elif criterio == "categoria" and valor in libro.categoria.lower():
                encontrados.append(libro)
        return encontrados

    def listar_prestados(self, id_usuario):
        if id_usuario in self.usuarios:
            return self.usuarios[id_usuario].libros_prestados
        return [