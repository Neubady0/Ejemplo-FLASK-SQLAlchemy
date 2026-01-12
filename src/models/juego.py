from src.config.db import db

class Juego(db.Model):
    __tablename__ = 'juegos'

    # Campos solicitados
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    plataforma = db.Column(db.String(50), nullable=False)
    precio = db.Column(db.Integer, nullable=False)

    def __init__(self, titulo, plataforma, precio):
        self.titulo = titulo
        self.plataforma = plataforma
        self.precio = precio

    # Método simple para convertir el objeto a diccionario
    # Esto ayuda a devolver JSON limpia y fácilmente
    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'plataforma': self.plataforma,
            'precio': self.precio
        }
