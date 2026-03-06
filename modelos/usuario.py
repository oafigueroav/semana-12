class Usuario:
    def _init_(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        # Requisito: Lista para libros prestados
        self.libros_prestados = []

    def _str_(self):
        return f"Usuario: {self.nombre} (ID: {self.id_usuario})"