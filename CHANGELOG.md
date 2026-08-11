# Changelog

## [1.0.0] - Baseline
- Emision de access tokens JWT con expiracion de 24h.
- Sin rotacion de llaves (llave de firma unica y estatica).

## [1.1.0] - CR-004-SEM4-MOYANO-DARIO
- Reduccion del tiempo de expiracion de access tokens de 24h a 1h.
- Rotacion automatica de llaves de firma cada 30 dias con periodo de gracia
  de 1h para validar tokens firmados con la llave anterior.
- Pruebas de integracion agregadas para expiracion y validacion cruzada de llaves.
