from flask_sqlalchemy import SQLAlchemy

# Inicializamos la extensión de SQLAlchemy
# Lo hacemos aquí para evitar importaciones circulares luego
db = SQLAlchemy()
