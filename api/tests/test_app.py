import unittest

from app import app


class CatalogoTest(unittest.TestCase):
    def setUp(self):
        self.cliente = app.test_client()

    def test_health(self):
        respuesta = self.cliente.get("/health")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.get_json()["status"], "ok")

    def test_documentos(self):
        datos = self.cliente.get("/api/documentos").get_json()
        self.assertEqual(datos["total"], len(datos["documentos"]))
        for documento in datos["documentos"]:
            self.assertTrue({"id", "titulo", "categoria", "version"} <= documento.keys())

    def test_filtro_por_categoria(self):
        datos = self.cliente.get("/api/documentos?categoria=formularios").get_json()
        self.assertEqual(datos["total"], 3)


if __name__ == "__main__":
    unittest.main()
