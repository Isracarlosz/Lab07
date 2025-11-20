from flask import Blueprint, jsonify
import requests 

cambio_bp = Blueprint('cambio_bp', __name__)

@cambio_bp.route('/tipo-cambio', methods=['GET'])
def ver_cambio():
    # API Pública
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    try:
        resp = requests.get(url)
        data = resp.json()
        return jsonify({
            "USD": 1.0,
            "EUR": data['rates']['EUR'],
            "PEN": data['rates']['PEN']
        })
    except:
        return jsonify({"error": "Error API externa"}), 500