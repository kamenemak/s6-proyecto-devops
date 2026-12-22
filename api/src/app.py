"""API del catálogo de documentos (datos simulados)."""
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos ficticios: no hay base de datos ni información real.
DOCUMENTOS = [
    {"id": 1, "titulo": "Procedimiento de compras", "categoria": "Procedimientos", "version": "2.1"},
    {"id": 2, "titulo": "Solicitud de permiso administrativo", "categoria": "Formularios", "version": "1.4"},
    {"id": 3, "titulo": "Reglamento interno de archivo", "categoria": "Reglamentos", "version": "3.0"},
    {"id": 4, "titulo": "Instructivo de correo institucional", "categoria": "Instructivos", "version": "1.0"},
    {"id": 5, "titulo": "Formulario de solicitud de materiales", "categoria": "Formularios", "version": "1.2"},
]


@app.get("/health")
def health():
    return jsonify(
        status="ok",
        entorno=os.getenv("APP_ENV", "local"),
        version=os.getenv("APP_VERSION", "1.0.0"),
    )


@app.get("/api/documentos")
def documentos():
    categoria = request.args.get("categoria")
    datos = [d for d in DOCUMENTOS if not categoria or d["categoria"].lower() == categoria.lower()]
    return jsonify(total=len(datos), documentos=datos)
