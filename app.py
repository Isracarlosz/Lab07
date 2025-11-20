import os
from flask import Flask, render_template
from db import db
from apig_wsgi import make_lambda_handler
from controllers.vehiculo_controller import vehiculo_bp
from controllers.cambio_controller import cambio_bp
# Ya no necesitamos importar el modelo Vehiculo aquí porque no vamos a insertar nada

app = Flask(__name__)

# --- CONFIGURACIÓN NATIVA DE NUBE ---
# Obtenemos credenciales directamente de las variables de entorno de Lambda
user = os.environ.get('DB_USER')
pwd  = os.environ.get('DB_PASS')
host = os.environ.get('DB_HOST')
name = os.environ.get('DB_NAME')

# Validación simple de seguridad para logs
if not all([user, pwd, host, name]):
    print("⚠️ ADVERTENCIA: Faltan variables de entorno. Verifica la configuración en Lambda.")

# Configuración de conexión a RDS
app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{user}:{pwd}@{host}:3306/{name}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicialización de componentes
db.init_app(app)
app.register_blueprint(vehiculo_bp)
app.register_blueprint(cambio_bp)

# --- ARRANQUE LAMBDA ---
with app.app_context():
    try:
        # create_all() se mantiene por seguridad: crea la tabla si NO existe.
        # Si la tabla ya existe (creada por tu script SQL), no hace nada.
        db.create_all()
        print("Conexión a Base de Datos: OK")
    except Exception as e:
        print(f"Error conectando a BD: {e}")

@app.route('/')
def index():
    return render_template('index.html')

# Handler para AWS Lambda
lambda_handler = make_lambda_handler(app)