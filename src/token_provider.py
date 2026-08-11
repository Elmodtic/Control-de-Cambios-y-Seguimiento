"""TokenProvider: emision y validacion de access tokens (JWT simulado) para AuthAPI.

CR-004-SEM4-MOYANO-DARIO: expiracion reducida a 1h y soporte de rotacion de
llaves de firma con periodo de gracia (la llave anterior sigue siendo valida
durante `grace_period_hours` tras la rotacion, para no invalidar sesiones activas).
"""

import base64
import hashlib
import hmac
import json


def _sign(key: str, payload: dict) -> str:
    body = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode()
    sig = hmac.new(key.encode(), body.encode(), hashlib.sha256).hexdigest()
    return f"{body}.{sig}"


def _verify(key: str, token: str):
    try:
        body, sig = token.split(".")
        expected = hmac.new(key.encode(), body.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, expected):
            return None
        return json.loads(base64.urlsafe_b64decode(body).decode())
    except Exception:
        return None


class TokenProvider:
    """Emite y valida tokens firmados con una unica llave activa (sin rotacion)."""

    def __init__(self, signing_key: str, expiration_hours: int = 1):
        self.signing_key = signing_key
        self.expiration_hours = expiration_hours

    def issue_token(self, subject: str, issued_at: float) -> str:
        payload = {
            "sub": subject,
            "iat": issued_at,
            "exp": issued_at + self.expiration_hours * 3600,
        }
        return _sign(self.signing_key, payload)

    def validate_token(self, token: str, now: float) -> bool:
        payload = _verify(self.signing_key, token)
        if payload is None:
            return False
        return now <= payload["exp"]


class RotatingTokenProvider(TokenProvider):
    """TokenProvider con rotacion de llaves y periodo de gracia (CR-004).

    Emite siempre con `current_key`. Valida contra `current_key` y, si dentro
    de `grace_period_hours` desde la rotacion, tambien contra `previous_key`.
    """

    def __init__(self, current_key: str, previous_key: str | None,
                 rotated_at: float, grace_period_hours: int = 1,
                 expiration_hours: int = 1):
        super().__init__(current_key, expiration_hours)
        self.previous_key = previous_key
        self.rotated_at = rotated_at
        self.grace_period_hours = grace_period_hours

    def validate_token(self, token: str, now: float) -> bool:
        if super().validate_token(token, now):
            return True
        within_grace = now <= self.rotated_at + self.grace_period_hours * 3600
        if self.previous_key and within_grace:
            payload = _verify(self.previous_key, token)
            if payload is not None and now <= payload["exp"]:
                return True
        return False
