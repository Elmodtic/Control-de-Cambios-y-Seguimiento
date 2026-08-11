# REQ-SEC-011 — Politica de expiracion y rotacion de tokens

**Historia de usuario:** Como Oficial de Seguridad quiero que los access tokens
tengan una vida util corta y que la llave de firma rote periodicamente, para
reducir la ventana de exposicion ante el robo o filtracion de un token.

**Criterios de aceptacion:**
1. Los access tokens emitidos expiran 1 hora despues de su emision.
2. La llave de firma rota cada 30 dias.
3. Durante 1 hora tras la rotacion, el servicio acepta tokens firmados con la
   llave anterior (periodo de gracia), evitando invalidar sesiones activas.
4. El cambio no afecta el formato del token ni el flujo de login de los clientes.
