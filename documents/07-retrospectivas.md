# 07. Retrospectivas y Lecciones Técnicas

## Balance Técnico del Desarrollo (Iteraciones Sprint 1 y Sprint 2)

### 1. Qué funcionó bien (Aciertos)
- **Arquitectura Modular en Django:** Separar las responsabilidades en aplicaciones independientes (`residents`, `certificates`, `spaces`, `bulletins`, `portal`) permitió incorporar el módulo de guardias, portón simulado y chat sin romper los flujos previos de certificados y reservas.
- **Generación de Certificados en Memoria (`BytesIO`):** La emisión dinámica de PDF con `ReportLab` y código QR evitó acumulación de archivos temporales en disco.
- **Uso de Grupos de Permisos Nativos (`auth_group`):** Permitir asignar y retirar el rol `Guardia` conservando la cuenta vecinal y el historial de auditoría simplificó la administración.

### 2. Incidencias Técnicas Detectadas y Resueltas (Lecciones Aprendidas)
| Incidencia Observada | Causa Raíz | Solución Aplicada |
| :--- | :--- | :--- |
| **Sensibilidad a mayúsculas en Linux (`base.HTML`)** | Al migrar de Windows a contenedor Docker Linux, Django no encontraba `base.html`. | Se estandarizaron todos los nombres de plantillas y rutas en minúsculas (`templates/base/base.html`). |
| **Dependencias exclusivas de Windows en `requirements.txt`** | Paquetes como `pywinpty` fallaban al construir la imagen Linux en Docker. | Se creó `requirements-docker.txt` limpio con dependencias multiplataforma. |
| **Unicidad en registro de residentes (`SUT-CP-011` / `MTC_00210`)** | Reenvío de formulario con correo/RUT ya existente en QA inicial. | Se reforzó `unique=True` en el modelo y validación temprana en formularios. |
| **Duplicidad de solicitudes de portón** | Posibilidad de enviar múltiples peticiones simultáneas mientras una seguía en `PENDING`. | Se añadió validación previa para informar solicitud pendiente y bloquear duplicados. |

### 3. Acciones de Mejora Continua
- Ejecutar sistemáticamente la matriz de regresión Docker (`SUT-REG-001` a `SUT-REG-018`) tras cada cambio de configuración.
- Mantener la separación estricta entre entorno local de desarrollo y parámetros productivos (`DEBUG=False`, HTTPS y secretos externos).
