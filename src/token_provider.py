"""TokenProvider: emision y validacion de access tokens (JWT simulado) para AuthAPI."""

import base64
import hashlib
import hmac
import json
import time


class TokenProvider:
    """Emite y valida tokens firmados con una llave activa (baseline v1.0: sin rotacion)."""

    def __init__(self, signing_key: str, expiration_hours: int = 24):
        self.signing_key = signing_key
        self.expiration_hours = expiration_hours

    def issue_token(self, subject: str, issued_at: float) -> str:
        payload = {
            "sub": subject,
            "iat": issued_at,
            "exp": issued_at + self.expiration_hours * 3600,
        }
        return self._sign(payload)

    def validate_token(self, token: str, now: float) -> bool:
        payload = self._verify(token)
        if payload is None:
            return False
        return now <= payload["exp"]

    def _sign(self, payload: dict) -> str:
        body = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode()
        sig = hmac.new(self.signing_key.encode(), body.encode(), hashlib.sha256).hexdigest()
        return f"{body}.{sig}"

    def _verify(self, token: str):
        try:
            body, sig = token.split(".")
            expected = hmac.new(self.signing_key.encode(), body.encode(), hashlib.sha256).hexdigest()
            if not hmac.compare_digest(sig, expected):
                return None
            return json.loads(base64.urlsafe_b64decode(body).decode())
        except Exception:
            return None
