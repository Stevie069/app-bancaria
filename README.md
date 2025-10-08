# App Bancaria — Proyecto Python (Procedural + POO + Docker)

Proyecto que simula una aplicación bancaria simple, con dos versiones:

* **v1_procedural:** versión inicial sin Programación Orientada a Objetos.
* **v2_oop:** versión refactorizada con clases, persistencia de usuarios y balances usando JSON.

## Estructura del proyecto

```
app-banco/
├── v1_procedural/
│   └── app.py
├── v2_oop/
│   ├── account.py
│   ├── app.py
│   └── accounts.json
├── Dockerfile
└── README.md
```

## Ejecución local

### Versión 1 (procedural)

```bash
cd v1_procedural
python3 app.py
```

### Versión 2 (OOP)

```bash
cd v2_oop
python3 app.py
```

El archivo `accounts.json` guarda los usuarios y balances localmente.
No requiere base de datos ni conexión a Internet.

## Ejecución con Docker

### Construir la imagen

Desde la carpeta raíz del proyecto:

```bash
docker build -t stevie069/app-bancaria:latest .
```

### Ejecutar el contenedor

Modo interactivo (para usar la app desde la terminal):

```bash
docker run -it --rm stevie069/app-bancaria:latest
```

Si quieres que los datos se guarden fuera del contenedor:

```bash
docker run -it --rm -v "$(pwd)/v2_oop:/app" stevie069/app-bancaria:latest
```

## Tecnologías utilizadas

* Python 3.11+
* Docker
* JSON (para almacenamiento local)

## Autor

**Steve (Stevie069)**
Proyecto realizado en Ubuntu 24.04
