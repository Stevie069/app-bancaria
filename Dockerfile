# Dockerfile para ejecutar la versión OOP de la app bancaria
FROM python:3.11-slim

# Crear directorio de trabajo
WORKDIR /app

# Copiar el código de la versión OOP
COPY v2_oop/ /app/

# Establecer permisos (por precaución)
RUN chmod -R a+rX /app

# Comando por defecto al iniciar el contenedor
ENTRYPOINT ["python", "app.py"]
