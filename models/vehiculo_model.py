from db import db

class Vehiculo(db.Model):
    __tablename__ = 'vehiculos_final' # Nombre único para evitar conflictos
    
    id = db.Column(db.Integer, primary_key=True)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    imagen = db.Column(db.String(255), nullable=True) # Guarda "yaris.jpg" o URL

    def to_dict(self):
        return {
            'id': self.id,
            'marca': self.marca, 
            'modelo': self.modelo,
            'anio': self.anio,
            'precio': float(self.precio),
            'imagen': self.imagen
        }