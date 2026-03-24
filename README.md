# Contraseña segura API

Se desarrollo esta Api en Flask para analizar la seguridad en las contraseñas

Permite evaluar si una contraseña cumple criterios mínimos de seguridad, como longitud, uso de mayúsculas, minúsculas, números y caracteres especiales.

## Tecnologías usadas
Python
Flask
Docker
curl
GitHub
Google Cloud Run

## Estructura del proyecto
app.py código fuente principal
requirements.txt  dependencias
Dockerfile  configuración del contenedor
README.md  documentación del proyecto

## Endpoints

### GET /
Devuelve un mensaje de bienvenida y datos básicos del API.

### GET /health
Verifica si el servicio está activo.

### GET /docs
Muestra documentación básica del API.

### POST /check-password
Analiza una contraseña y devuelve un resultado en JSON.

### Ejemplo de request
```json
{
  "password": "MiClave123!"
}