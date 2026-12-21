from django.test import TestCase
from django.contrib.auth import get_user_model

from clientes.models import Cliente


class ApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            username="apiadmin",
            password="ContrasenaSegura123!",
            first_name="Cesar",
            last_name="Moreira",
            is_staff=True,
        )
        cls.cliente = Cliente.objects.create(
            cedula="0999999999",
            nombres="Cliente",
            apellidos="Prueba",
            email="cliente@example.com",
            telefono="0999999999",
            ciudad="Guayaquil",
        )

    def test_coleccion_clientes_entrega_json(self):
        response = self.client.get("/api/clientes/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["cedula"], "0999999999")

    def test_detalle_cliente_entrega_json(self):
        response = self.client.get(f"/api/clientes/{self.cliente.pk}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["nombre_completo"], "Cliente Prueba")

    def test_api_es_solo_lectura(self):
        response = self.client.post("/api/clientes/", data={})
        self.assertEqual(response.status_code, 405)

    def test_login_devuelve_token_y_usuario(self):
        response = self.client.post(
            "/api/auth/login/",
            data={"username": "apiadmin", "password": "ContrasenaSegura123!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["token"])
        self.assertEqual(response.json()["user"]["username"], "apiadmin")
        self.assertEqual(response.json()["user"]["role"], "personal")

    def test_login_rechaza_credenciales_incorrectas(self):
        response = self.client.post(
            "/api/auth/login/",
            data={"username": "apiadmin", "password": "incorrecta"},
        )
        self.assertEqual(response.status_code, 400)

    def test_me_y_logout_requieren_token(self):
        login = self.client.post(
            "/api/auth/login/",
            data={"username": "apiadmin", "password": "ContrasenaSegura123!"},
        )
        token = login.json()["token"]

        unauthorized = self.client.get("/api/auth/me/")
        self.assertEqual(unauthorized.status_code, 401)

        headers = {"HTTP_AUTHORIZATION": f"Token {token}"}
        current_user = self.client.get("/api/auth/me/", **headers)
        self.assertEqual(current_user.status_code, 200)
        self.assertEqual(current_user.json()["user"]["full_name"], "Cesar Moreira")

        logout = self.client.post("/api/auth/logout/", **headers)
        self.assertEqual(logout.status_code, 204)
        after_logout = self.client.get("/api/auth/me/", **headers)
        self.assertEqual(after_logout.status_code, 401)
