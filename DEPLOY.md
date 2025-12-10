# 🚀 Guía de Despliegue en Railway

Esta guía te ayudará a desplegar la aplicación Generador de PDFs CHVS en Railway.

## 📋 Requisitos Previos

- Cuenta de GitHub
- Cuenta de Railway (gratis en [railway.app](https://railway.app))

## 🔧 Pasos para Desplegar

### 1. Preparar el Repositorio Local

```bash
# Inicializar git (si no está inicializado)
git init

# Agregar todos los archivos
git add .

# Hacer commit inicial
git commit -m "Initial commit: Generador de PDFs CHVS"

# Cambiar a rama main
git branch -M main
```

### 2. Subir a GitHub

1. Crea un nuevo repositorio en GitHub:
   - Ve a [github.com/new](https://github.com/new)
   - Elige un nombre para tu repositorio (ej: `generador-pdfs-chvs`)
   - No inicialices con README, .gitignore o licencia
   - Haz clic en "Create repository"

2. Conecta tu repositorio local:
   ```bash
   git remote add origin https://github.com/TU-USUARIO/TU-REPOSITORIO.git
   git push -u origin main
   ```

### 3. Desplegar en Railway

1. **Iniciar sesión en Railway**:
   - Ve a [railway.app](https://railway.app)
   - Inicia sesión con tu cuenta de GitHub

2. **Crear nuevo proyecto**:
   - Haz clic en "New Project"
   - Selecciona "Deploy from GitHub repo"
   - Autoriza Railway para acceder a tus repositorios
   - Selecciona tu repositorio

3. **Configuración automática**:
   - Railway detectará automáticamente que es una aplicación Python
   - Usará el `Procfile` o `railway.json` para configurar el despliegue
   - No se requiere configuración adicional

4. **Variables de entorno** (opcional):
   - Railway no requiere variables de entorno para esta aplicación
   - Si necesitas agregar alguna en el futuro, ve a "Variables"

5. **Desplegar**:
   - Railway comenzará a construir y desplegar automáticamente
   - Puedes ver el progreso en la pestaña "Deployments"
   - Una vez completado, obtendrás una URL pública

### 4. Acceder a la Aplicación

- Railway generará una URL única para tu aplicación
- Ejemplo: `https://tu-app.up.railway.app`
- Esta URL estará disponible públicamente
- Puedes compartirla con tus usuarios

## 🔄 Actualizaciones

Para actualizar la aplicación:

```bash
# Hacer cambios en tu código local
git add .
git commit -m "Descripción de los cambios"
git push origin main
```

Railway detectará automáticamente los cambios y desplegará una nueva versión.

## 📊 Monitoreo

- **Logs**: Ve a la pestaña "Deployments" para ver los logs en tiempo real
- **Métricas**: Railway muestra uso de CPU, memoria y red
- **Historial**: Puedes ver todas las versiones desplegadas

## 💰 Costos

- Railway ofrece un plan gratuito generoso
- Incluye $5 de crédito mensual
- Para aplicaciones pequeñas/medianas, suele ser suficiente
- Consulta [railway.app/pricing](https://railway.app/pricing) para más detalles

## 🐛 Solución de Problemas

### La aplicación no inicia
- Verifica los logs en Railway
- Asegúrate de que `requirements.txt` tenga todas las dependencias
- Verifica que `app.py` esté en la raíz del proyecto

### Error de puerto
- Railway configura automáticamente el puerto
- El `Procfile` usa `$PORT` que Railway proporciona
- No necesitas configurar nada manualmente

### Dependencias faltantes
- Revisa `requirements.txt`
- Asegúrate de incluir todas las librerías necesarias
- Railway instalará automáticamente las dependencias

## 📝 Notas Adicionales

- Railway puede tardar 2-5 minutos en el primer despliegue
- Los despliegues posteriores son más rápidos
- Puedes configurar un dominio personalizado en Railway
- Railway ofrece SSL automático (HTTPS)

## 🔗 Enlaces Útiles

- [Documentación de Railway](https://docs.railway.app)
- [Guía de Python en Railway](https://docs.railway.app/guides/python)
- [Soporte de Railway](https://railway.app/help)

