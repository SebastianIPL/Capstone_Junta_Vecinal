# 04. Product Backlog

| ID | Historia de Usuario | Prioridad | Criterio de Aceptación Principal | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **HU-01** | Como vecino quiero registrarme con mi RUT para solicitar acceso a la plataforma | Alta | Registro válido con RUT Módulo 11 y estado comunicado | Implementado |
| **HU-02** | Como directiva quiero revisar inscripciones para autorizar residentes | Alta | Solicitudes visibles y resolución permitida solo a roles autorizados | Implementado |
| **HU-03** | Como residente quiero iniciar sesión para ver mis trámites | Alta | Credenciales válidas dan acceso y sesión protegida | Implementado |
| **HU-04** | Como residente quiero solicitar certificados para obtener documentos | Alta | Solicitud con respaldo, visualización de estado y descarga PDF/QR | Implementado |
| **HU-05** | Como directiva quiero configurar la firma y aprobar certificados | Alta | Aprobación/rechazo desde consola directiva y emisión controlada | Implementado |
| **HU-06** | Como residente quiero reservar espacios comunitarios | Alta | Validación anti-solapamiento horario y seguimiento de estado | Implementado |
| **HU-07** | Como directiva quiero administrar proyectos comunitarios | Media | Gestión controlada y consulta por residentes | Implementado |
| **HU-08** | Como directiva quiero publicar avisos con vigencia e imágenes | Alta | Publicación y expiración respetadas en el muro público | Implementado |
| **HU-09** | Como vecino quiero acceder a grupos comunitarios de WhatsApp | Media | Redirección al grupo vigente configurado por administración | Implementado |
| **HU-10** | Como directiva quiero administrar enlaces de cámaras públicas | Media | Altas, bajas y visualización autorizadas | Implementado |
| **HU-11** | Como residente quiero solicitar atención al portón (simulación) | Media | Solicitud simulada registrada sin envío real de SMS/llamada y bloqueo de duplicados | Implementado |
| **HU-12** | Como guardia quiero procesar solicitudes de acceso y responder chat | Media | Solo perfiles habilitados (`Guardia`) pueden aprobar/rechazar y chatear | Implementado |
| **HU-13** | Como responsable técnico quiero ejecutar SUT en Docker | Alta | Imagen construida, servicios `web` y `db` (PostgreSQL) operativos | Implementado |
| **HU-14** | Como responsable técnico quiero mantener datos y secretos protegidos | Alta | Variables privadas fuera de Git (`.env` en `.gitignore`) y rutas protegidas | Implementado |
