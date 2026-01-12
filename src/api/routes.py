from flask import Blueprint, request, jsonify
from src.config.db import db
from src.models.juego import Juego

# Creamos un Blueprint para agrupar las rutas
# Esto nos permite tener las rutas separadas del main.py
api_bp = Blueprint('api', __name__)

# -------------------------------------------------------------
# RUTAS PARA LA API (CRUD)
# -------------------------------------------------------------

# 1. POST /api/juegos (Crear un juego nuevo)
@api_bp.route('/juegos', methods=['POST'])
def crear_juego():
    data = request.get_json()
    
    # Validamos que lleguen todos los datos (básico)
    if not data or 'titulo' not in data or 'plataforma' not in data or 'precio' not in data:
        return jsonify({'mensaje': 'Faltan datos obligatorios'}), 400

    nuevo_juego = Juego(
        titulo=data['titulo'],
        plataforma=data['plataforma'],
        precio=int(data['precio'])
    )

    try:
        db.session.add(nuevo_juego)
        db.session.commit()
        return jsonify(nuevo_juego.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 2. GET /api/juegos (Listar todos)
@api_bp.route('/juegos', methods=['GET'])
def listar_juegos():
    juegos = Juego.query.all()
    lista_juegos = []
    
    for juego in juegos:
        lista_juegos.append(juego.to_dict())
    
    return jsonify(lista_juegos), 200


# 3. GET /api/juegos/<id> (Listar uno por ID)
@api_bp.route('/juegos/<int:id>', methods=['GET'])
def obtener_juego(id):
    juego = Juego.query.get(id)
    
    if not juego:
        return jsonify({'mensaje': 'Juego no encontrado'}), 404
        
    return jsonify(juego.to_dict()), 200


# 4. PUT /api/juegos/<id> (Modificar)
@api_bp.route('/juegos/<int:id>', methods=['PUT'])
def modificar_juego(id):
    juego = Juego.query.get(id)
    
    if not juego:
        return jsonify({'mensaje': 'Juego no encontrado'}), 404

    data = request.get_json()
    
    # Actualizamos solo lo que nos envíen (o todo, según se prefiera, aquí actualizamos si existe)
    if 'titulo' in data:
        juego.titulo = data['titulo']
    if 'plataforma' in data:
        juego.plataforma = data['plataforma']
    if 'precio' in data:
        juego.precio = int(data['precio'])
        
    try:
        db.session.commit()
        return jsonify(juego.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 5. DELETE /api/juegos/<id> (Borrar)
@api_bp.route('/juegos/<int:id>', methods=['DELETE'])
def borrar_juego(id):
    juego = Juego.query.get(id)
    
    if not juego:
        return jsonify({'mensaje': 'Juego no encontrado'}), 404
        
    try:
        db.session.delete(juego)
        db.session.commit()
        return jsonify({'mensaje': 'Juego eliminado correctamente'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
