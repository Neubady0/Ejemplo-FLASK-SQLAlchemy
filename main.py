from flask import Flask, render_template
from src.config.config import Config
from src.config.db import db
from src.api.routes import api_bp

# Configuración básica de la app
app = Flask(__name__)
app.config.from_object(Config)

# Inicializamos la base de datos con la app
db.init_app(app)

# Registramos el Blueprint de las rutas
# url_prefix='/api' hace que todas las rutas empiecen por /api
app.register_blueprint(api_bp, url_prefix='/api')

# Ruta raíz para que no salga error 404 al abrir el navegador
@app.route('/')
def home():
    return render_template('index.html')

# Creamos las tablas si no existen antes de arrancar
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    # Debug=True para ver errores mientras desarrollas
    app.run(debug=True, port=5000)
