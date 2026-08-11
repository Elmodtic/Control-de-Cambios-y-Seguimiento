"""AuthService: capa de aplicacion que expone login/refresh usando TokenProvider."""

from src.token_provider import TokenProvider


class AuthService:
    def __init__(self, token_provider: TokenProvider):
        self.token_provider = token_provider

    def login(self, subject: str, now: float) -> str:
        return self.token_provider.issue_token(subject, now)

    def is_session_valid(self, token: str, now: float) -> bool:
        return self.token_provider.validate_token(token, now)
