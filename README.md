# AuthAPI — Servicio de Autenticacion (API REST)

Servicio de autenticacion que emite y valida access tokens (JWT simulado) para los
microservicios de la plataforma. Este repositorio soporta la practica **Control de
Cambios y Seguimiento (Frecuente 2 - Parcial II, Semana 4)**.

## Componentes

- `src/token_provider.py` — emision y validacion de tokens firmados.
- `src/auth_service.py` — capa de aplicacion (login / validacion de sesion).
- `config/auth.config.yaml` — configuracion de expiracion y rotacion de llaves.
- `tests/test_auth_integration.py` — pruebas de integracion.

## Estado actual

Ver `CHANGELOG.md` y el CR asociado en `CR/CR-004-SEM4-MOYANO-DARIO.md`.
