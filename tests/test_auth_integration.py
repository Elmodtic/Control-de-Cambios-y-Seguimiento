"""Pruebas de integracion para CR-004-SEM4-MOYANO-DARIO.

TC-AUTH-01: el token expira a la 1h (ya no a las 24h).
TC-AUTH-02: un token emitido con la llave anterior sigue siendo valido dentro
            del periodo de gracia tras la rotacion.
TC-AUTH-03: un token emitido con la llave anterior es rechazado fuera del
            periodo de gracia.
TC-AUTH-04: el flujo de login/validacion de un cliente existente no cambia
            (mismo formato de token, mismo metodo is_session_valid).
"""

import unittest

from src.auth_service import AuthService
from src.token_provider import RotatingTokenProvider, TokenProvider

HOUR = 3600


class TestTokenExpiration(unittest.TestCase):
    def test_tc_auth_01_token_expira_en_1h(self):
        provider = TokenProvider(signing_key="k1", expiration_hours=1)
        now = 1_700_000_000.0
        token = provider.issue_token("user-1", now)

        self.assertTrue(provider.validate_token(token, now + 59 * 60))
        self.assertFalse(provider.validate_token(token, now + 61 * 60))


class TestKeyRotation(unittest.TestCase):
    def setUp(self):
        self.now = 1_700_000_000.0
        self.previous_key = "key-2026-07"
        self.current_key = "key-2026-08"

    def test_tc_auth_02_token_llave_anterior_dentro_de_gracia(self):
        old_provider = TokenProvider(signing_key=self.previous_key, expiration_hours=1)
        token = old_provider.issue_token("user-2", self.now)

        rotated_at = self.now + 30 * 60
        rotating = RotatingTokenProvider(
            current_key=self.current_key,
            previous_key=self.previous_key,
            rotated_at=rotated_at,
            grace_period_hours=1,
            expiration_hours=1,
        )
        self.assertTrue(rotating.validate_token(token, rotated_at + 30 * 60))

    def test_tc_auth_03_token_llave_anterior_fuera_de_gracia(self):
        old_provider = TokenProvider(signing_key=self.previous_key, expiration_hours=24)
        token = old_provider.issue_token("user-3", self.now)

        rotated_at = self.now
        rotating = RotatingTokenProvider(
            current_key=self.current_key,
            previous_key=self.previous_key,
            rotated_at=rotated_at,
            grace_period_hours=1,
            expiration_hours=1,
        )
        self.assertFalse(rotating.validate_token(token, rotated_at + 2 * HOUR))

    def test_tc_auth_04_flujo_login_cliente_sin_cambios(self):
        rotating = RotatingTokenProvider(
            current_key=self.current_key,
            previous_key=self.previous_key,
            rotated_at=self.now,
            grace_period_hours=1,
            expiration_hours=1,
        )
        service = AuthService(rotating)
        token = service.login("user-4", self.now)
        self.assertTrue(service.is_session_valid(token, self.now + 10 * 60))


if __name__ == "__main__":
    unittest.main()
