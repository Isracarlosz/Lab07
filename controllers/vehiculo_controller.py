from flask import Blueprint, request, jsonify
from models.vehiculo_model import Vehiculo
from db import db

vehiculo_bp = Blueprint('vehiculo_bp', __name__)

@vehiculo_bp.route('/vehiculos', methods=['GET'])
def listar():
    vehiculos = Vehiculo.query.all()
    return jsonify([v.to_dict() for v in vehiculos])

@vehiculo_bp.route('/vehiculos', methods=['POST'])
def crear():
    data = request.get_json()
    
    # Si no envían imagen, ponemos una por defecto .jpeg
    img = data.get('imagen', '')
    if not img:
        img = 'default.jpeg' # <--- Actualizado a .jpeg

    nuevo = Vehiculo(
        marca=data['marca'], 
        modelo=data['modelo'],
        anio=data['anio'], 
        precio=data['precio'],
        imagen=img  
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify(nuevo.to_dict()), 201

@vehiculo_bp.route('/vehiculos/<int:id>', methods=['DELETE'])
def borrar(id):
    v = Vehiculo.query.get(id)
    if v:
        db.session.delete(v)
        db.session.commit()
        return jsonify({'msg': 'Eliminado'})
    return jsonify({'error': 'No encontrado'}), 404