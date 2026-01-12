from main import app
from src.config.db import db
from src.models.juego import Juego

def cargar_datos():
    # Creamos el contexto de la aplicación para poder acceder a la BD
    with app.app_context():
        # Verificamos si ya hay datos para no duplicar
        if Juego.query.count() > 0:
            print("¡La base de datos ya tiene datos!")
            return

        # Creamos algunos juegos de ejemplo
        juego1 = Juego(titulo="The Legend of Zelda: Breath of the Wild", plataforma="Nintendo Switch", precio=59)
        juego2 = Juego(titulo="God of War Ragnarok", plataforma="PlayStation 5", precio=79)
        juego3 = Juego(titulo="Elden Ring", plataforma="PC", precio=49)
        juego4 = Juego(titulo="Super Mario Odyssey", plataforma="Nintendo Switch", precio=45)
        juego5 = Juego(titulo="Cyberpunk 2077", plataforma="Xbox Series X", precio=30)

        # Añadimos a la sesión
        db.session.add(juego1)
        db.session.add(juego2)
        db.session.add(juego3)
        db.session.add(juego4)
        db.session.add(juego5)

        # Guardamos los cambios
        db.session.commit()
        print("¡Datos de prueba insertados correctamente!")

if __name__ == '__main__':
    cargar_datos()
