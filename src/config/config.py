import os

class Config:
    # Configuración base de la base de datos
    # Se crea el archivo juegos.db en la carpeta instance o root dependiendo de como ejecutes
    # Usamos ruta relativa simple para que sea fácil
    SQLALCHEMY_DATABASE_URI = 'sqlite:///juegos.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
