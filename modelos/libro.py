class Libro:
    def _init_(self, titulo, autor, categoria, isbn):
        # Requisito: Título y autor en una tupla
        self.datos_basicos = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    @property
    def titulo(self):
        return self.datos_basicos[0]

    @property
    def autor(self):
        return self.datos_basicos[1]

    def _str_(self):
        return f"[{self.isbn}] {self.titulo} - {self.autor} ({self.categoria})