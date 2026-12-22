# Catálogo de documentos (DEVPS1301, Tarea Unidad 2)

Solución local con dos servicios: `frontend` (Nginx) y `api` (Python Flask).

    Navegador -> frontend (Nginx, 8080) -> api (Flask, 5000, solo red interna)

## Requisitos
Git, Docker Desktop con Docker Compose y un navegador.

## Instalación y ejecución
    git clone https://github.com/kamenemak/s6-proyecto-devops.git
    cd s6-proyecto-devops
    cp .env.example .env
    docker compose config
    docker compose up -d --build
    docker compose ps

Abrir http://localhost:8080. Si el puerto está ocupado, cambiar `APP_PORT` en `.env`.

## Pruebas y verificación
    docker compose run --rm --no-deps api python -m unittest discover -s tests -v
    curl http://localhost:8080/health
    curl http://localhost:8080/api/documentos

## Logs y detención
    docker compose logs frontend api
    docker compose down

## Seguridad
- `.env` está excluido en `.gitignore`; solo se publica `.env.example` con valores ficticios.
- La API no publica puertos al equipo anfitrión y se ejecuta con un usuario sin privilegios.
- La configuración de Nginx se monta en solo lectura.

## Estructura
- `frontend/`: interfaz web y Dockerfile
- `api/`: código (`src/`), pruebas (`tests/`) y Dockerfile
- `config/`: configuración de Nginx
- `.github/workflows/`: pipeline de integración continua
- `evidencias/`: capturas de ejecución
