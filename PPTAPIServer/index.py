import os
from flask import Flask
from flask_cors import CORS
from flask_socketio import SocketIO

app = Flask(__name__)

# Leer variables de entorno (definidas en Render o en .env local)
app.secret_key = os.environ.get('SECRET_KEY', 'IsAdamAligheri')
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# CORS: en producción puedes cambiar "*" por tu dominio frontend
FRONTEND_URL = os.environ.get('FRONTEND_URL', '*')
CORS(app, resources={"/*": {"origins": FRONTEND_URL}})

# SocketIO con eventlet como async_mode para producción en Render
socketio = SocketIO(app, cors_allowed_origins=FRONTEND_URL, async_mode='eventlet')

# Importa tus rutas HTTP
from routes.danRouters import *

# Importa tus servicios socket y registra eventos
from services.danSocketServices import *

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port, use_reloader=False, log_output=True)
