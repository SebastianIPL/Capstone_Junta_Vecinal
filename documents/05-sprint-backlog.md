# 05. Sprint Backlog

## Resumen de Iteraciones del Proyecto

### Sprint 0: Configuración Base e Infraestructura (Cerrado)
- Inicialización de repositorio GitHub (`SebastianIPL/Capstone_Junta_Vecinal`).
- Estructura modular Django (`config`, `residents`, `certificates`, `spaces`, `projects`, `bulletins`, `portal`).
- Configuración inicial de `Dockerfile`, `docker-compose.yml` y `.gitignore`.

### Sprint 1: Núcleo Transaccional Vecinal — Hito 50% (Cerrado)
- **Trazabilidad:** Casos históricos `SUT-CP-001` a `SUT-CP-060` aprobados.
- **Entregables:** Validación de RUT Módulo 11, autenticación, emisión de certificados PDF con QR, catálogo y reservas anti-solapamiento, y panel de control directivo.

### Sprint 2 / Cierre: Seguridad Simulada, Comunicación y Contenerización
- **Trazabilidad:** Casos `SUT-CP-151` a `SUT-CP-160` + Matriz de regresión Docker `SUT-REG-001` a `SUT-REG-018`.
- **Tareas:**

| Tarea | HU Asociada | Resultado Esperado | Estado |
| :--- | :---: | :--- | :--- |
| Implementar control de portón simulado y bloqueo de duplicados | HU-11 / HU-12 | Registro de solicitud SMS/llamada simulada y resolución por guardia | Implementado |
| Implementar chat privado vecino–guardia y gestión de guardias | HU-12 | Conversaciones aisladas por usuario y asignación por grupo Django | Implementado |
| Estabilizar módulo de cámaras públicas y enlaces comunitarios | HU-09 / HU-10 | Visualización controlada desde el portal | Implementado |
| Consolidar entorno Docker Compose (Gunicorn + PostgreSQL) | HU-13 | Servicios `web` y `db` operativos con volumen persistente | En verificación (`SUT-REG`) |
| Completar documentación técnica y plan de pruebas en GitHub | HU-13 / HU-14 | Carpeta `/docs` e índice navegable en `README.md` | Completado |
