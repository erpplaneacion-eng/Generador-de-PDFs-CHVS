# 📄 Generador de PDFs CHVS

Aplicación web para generar PDFs automáticamente desde archivos Excel, con capacidad de ajustar coordenadas de campos y dos modos de trabajo.

## 🚀 Características

- ✅ Carga de archivos Excel y PDF
- ✅ Ajuste de coordenadas en tiempo real (subir, bajar, izquierda, derecha)
- ✅ Tres modos de trabajo:
  - **Hoja en Blanco (Foliar)**: Crea PDFs en blanco con solo los valores
  - **PDF Escaneado**: Usa una plantilla PDF como base
  - **Modo Personalizado**: Define tus propios campos, selecciona columnas y ajusta coordenadas
- ✅ Vista previa de coordenadas actuales
- ✅ Generación de PDFs múltiples automática
- ✅ Interfaz intuitiva y profesional
- ✅ Soporte para múltiples tipos de datos (texto, número, moneda, número a letras)
- ✅ Configuración flexible de campos personalizados

## 📋 Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## 🔧 Instalación

1. Clona o descarga este repositorio
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

Para ejecutar la aplicación:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 📖 Uso

### Modos Estándar (Hoja en Blanco / PDF Escaneado)

1. **Selecciona el modo de trabajo** en la barra lateral
2. **Carga los archivos necesarios**:
   - Excel: Debe tener las columnas: `Nombre`, `Cedula`, `Valor a Pagar`
   - PDF: Solo necesario si usas modo "PDF Escaneado"
3. **Ajusta las coordenadas** usando los botones ⬆️ ⬇️ ⬅️ ➡️
4. **Genera el PDF** y descárgalo

### Modo Personalizado

1. Selecciona "Modo Personalizado"
2. Carga tu archivo Excel (cualquier estructura)
3. Haz clic en "Agregar Campo" para crear campos personalizados
4. Para cada campo:
   - Define nombre, tipo, coordenadas y fuente
   - Asigna una columna del Excel
5. Carga PDF (opcional)
6. Genera el PDF

## 📁 Estructura del Excel

El archivo Excel debe tener las siguientes columnas:
- `Nombre`: Nombre de la persona
- `Cedula`: Cédula de la persona
- `Valor a Pagar`: Valor numérico a convertir

## 🎨 Campos Ajustables

- **Me adeuda la suma de**: Valor numérico formateado
- **Valor en Letras**: Valor convertido a letras en español
- **VALOR A PAGAR**: Valor numérico formateado

## 🌐 Despliegue

### Opción 1: Railway (Recomendado)

Railway es una plataforma de despliegue simple y gratuita:

1. **Preparar el repositorio**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   ```

2. **Subir a GitHub**:
   - Crea un nuevo repositorio en GitHub
   - Conecta tu repositorio local:
     ```bash
     git remote add origin https://github.com/tu-usuario/tu-repositorio.git
     git push -u origin main
     ```

3. **Desplegar en Railway**:
   - Ve a [Railway](https://railway.app)
   - Inicia sesión con tu cuenta de GitHub
   - Haz clic en "New Project"
   - Selecciona "Deploy from GitHub repo"
   - Elige tu repositorio
   - Railway detectará automáticamente la configuración
   - La aplicación estará disponible en una URL pública

4. **Configuración en Railway**:
   - Railway usará automáticamente el `Procfile` o `railway.json`
   - El puerto se configurará automáticamente con la variable `$PORT`
   - No se requiere configuración adicional

### Opción 2: Streamlit Cloud

1. **Sube el código a GitHub** (igual que arriba)
2. **Conecta en Streamlit Cloud**:
   - Ve a [Streamlit Cloud](https://streamlit.io/cloud)
   - Conecta tu repositorio de GitHub
   - Selecciona el archivo `app.py` como punto de entrada
   - La aplicación estará disponible públicamente

### Opción 3: Servidor Local

Para ejecutar localmente o en un servidor:

```bash
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### Opción 4: Docker (Opcional)

Si prefieres usar Docker:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

```bash
docker build -t generador-pdfs .
docker run -p 8501:8501 generador-pdfs
```

## 📝 Notas

- Los ajustes de coordenadas se guardan durante la sesión
- Puedes resetear las coordenadas a los valores predeterminados en cualquier momento
- El modo "Hoja en Blanco" es útil para crear documentos desde cero

## 🐛 Solución de Problemas

Si encuentras errores:
- Verifica que el Excel tenga las columnas correctas
- Asegúrate de que el PDF esté en formato válido
- Revisa que todas las dependencias estén instaladas

## 📧 Soporte

Para problemas o sugerencias, contacta al equipo de desarrollo.

