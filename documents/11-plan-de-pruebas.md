# 11. Plan de Pruebas y Verificación de Calidad

## 1. Consolidación de Instrumentos de Prueba
El aseguramiento de calidad de **SUT** se estructura en tres niveles trazables con las planillas Excel del proyecto (`SUT_Plan_Pruebas_160_ID_Formales.xlsx` y `Matriz_Evidencias_y_Pruebas.xlsx`):

| Instrumento / Suite | Rango de ID | Cantidad | Estado Documentado | Alcance |
| :--- | :--- | :---: | :--- | :--- |
| **Planilla Histórica STP** | `SUT-CP-001` a `SUT-CP-150` | 150 | 60 Aprobados / 90 Pendientes | Identidad RUT, Directiva, Certificados QR, Reservas, Proyectos y Avisos. |
| **Informe Técnico Semana 19** | `SUT-CP-151` a `SUT-CP-160` | 10 | 10 Aprobados (Histórico) | Flujos operativos de acceso, certificados PDF/QR y reservas. |
| **Regresión Docker / PostgreSQL** | `SUT-REG-001` a `SUT-REG-018` | 18 | Planificado / Por ejecutar en contenedor | Validación integral en Linux Docker (auth, permisos, portón simulado, WhiteNoise y `.env`). |

## 2. Casos de Regresión Críticos (`SUT-REG-001` a `SUT-REG-018`)
| Caso | Área | Descripción | Resultado Esperado |
| :--- | :--- | :--- | :--- |
| `SUT-REG-001` | Autenticación | Login residente activo en PostgreSQL | Acceso al dashboard y sesión activa |
| `SUT-REG-002` | Seguridad | Acceso anónimo a recurso protegido | Redirección a `/login/` |
| `SUT-REG-003` | Permisos | Residente intenta acceder a `/directiva/` | Acceso denegado |
| `SUT-REG-004` | Registro | Solicitud de registro con RUT válido | Solicitud persistida para aprobación |
| `SUT-REG-005` | Certificados | Solicitud con comprobante adjunto | Guardado en BD sin exposición pública |
| `SUT-REG-006` | Certificados | Aprobación y descarga de PDF con QR | PDF válido generado con UUIDv4 |
| `SUT-REG-007` | Privacidad | Descarga de certificado de otro usuario | Acceso rechazado |
| `SUT-REG-008` | Reservas | Solicitud de horario ya ocupado | `clean()` bloquea solapamiento |
| `SUT-REG-009` | Reservas | Solicitud en fecha anterior a hoy | Validación rechaza fecha pasada |
| `SUT-REG-010` | Avisos | Publicación con fecha de expiración | Solo avisos vigentes visibles |
| `SUT-REG-011` | Comunicación | Enlace a grupo WhatsApp vecinal | Redirección al enlace configurado |
| `SUT-REG-012` | Portón | Solicitud simulada vía SMS o llamada | Registro en BD sin envío SMS/llamada real |
| `SUT-REG-013` | Guardia | Guardia aprueba/rechaza solicitud y usa chat | Estado, autoría y mensajes guardados |
| `SUT-REG-014` | Infraestructura | Reinicio de contenedores Docker | Persistencia de datos en volumen PostgreSQL |
| `SUT-REG-015` | Estáticos | Carga de CSS/JS con WhiteNoise | Recursos servidos con HTTP 200 |
| `SUT-REG-016` | Plantillas Linux | Renderizado de `base.html` en minúsculas | Sin errores `TemplateDoesNotExist` |
| `SUT-REG-017` | Seguridad Git | Revisión de `.gitignore` | `.env` y secretos ignorados |
| `SUT-REG-018` | Producción | Revisión de parámetros de despliegue | `DEBUG=False` y HTTPS antes de publicar |

## 3. Comandos de Verificación Técnica
```bash
docker compose config --quiet
docker compose ps
docker compose exec web python manage.py check
docker compose exec web python manage.py showmigrations
docker compose exec web python manage.py test
```
