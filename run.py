#!/usr/bin/env python3
import os
import subprocess
import sys

# Obtener el puerto de la variable de entorno
port = os.environ.get('PORT', '8501')

# Ejecutar streamlit
cmd = [
    sys.executable, '-m', 'streamlit', 'run', 'app.py',
    '--server.port', str(port),
    '--server.address', '0.0.0.0'
]

subprocess.run(cmd)

