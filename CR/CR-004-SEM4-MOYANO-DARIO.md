# CR-004-SEM4-MOYANO-DARIO

- **Proyecto:** API REST — AuthAPI (Servicio de Autenticacion)
- **Tipo de cambio:** Configuracion (seguridad)
- **Descripcion:** Reducir la expiracion de access tokens de 24h a 1h y
  habilitar rotacion automatica de llaves de firma (30 dias) con periodo de
  gracia de 1h.
- **Motivo:** Seguridad / cumplimiento (OWASP ASVS V3 — gestion de sesiones y llaves).
- **Prioridad:** Alta
- **Solicitante:** Oficial de Seguridad / DevOps
- **Fecha:** 11/08/2026
- **Elementos de configuracion afectados:** Config, Codigo, Pruebas, Docs

## Trazabilidad

| Artefacto | Referencia |
|---|---|
| Requisito | `docs/REQ-SEC-011.md` |
| Rama de cambio | `change/CR-004-token-expiration` |
| Commit de baseline | `51df4e8` (tag `v1.0.0`) |
| Commit del cambio | `21197ea` |
| Commit de merge a main | `a27f296` |
| Pruebas | `tests/test_auth_integration.py` — TC-AUTH-01..04 (4/4 PASS) |
| Release | tag `v1.1.0` — ver `CHANGELOG.md` |
