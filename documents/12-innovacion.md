# 12. Propuesta de Innovación

## 1. Problema y Contexto Social
Las juntas de vecinos en Chile (Ley N° 19.418) suelen gestionar trámites, certificados y coordinación comunitaria mediante cuadernos físicos, mensajes informales dispersos y atención presencial limitada. Las plataformas comerciales existentes en el mercado están diseñadas para edificios o condominios privados con altos costos mensuales, dejando desatendidas a las organizaciones territoriales sin fines de lucro.

## 2. Aporte e Innovación Incremental de SUT
- **Centralización Comunitaria Integral:** Reúne en un solo portal web responsivo el padrón vecinal, emisión de certificados, reserva de espacios, avisos, cámaras públicas, chat comunitario y control de acceso barrial.
- **Verificación Criptográfica de Certificados:** Genera documentos PDF dinámicos en memoria con folio único `UUIDv4` y código QR escaneable, otorgando trazabilidad y confianza frente a instituciones externas.
- **Equidad y Transparencia en Recintos:** Bloqueo automático de solapamientos horarios directamente en la lógica del servidor (`ORM clean()`).
- **Seguridad Barrial Colaborativa (Simulación Escalable):** Incorpora roles de `Guardia`, solicitudes de apertura de portón y canal de comunicación directo vecino–guardia, preparado para evolucionar hacia hardware IoT/GSM real en fases posteriores.
- **Despliegue Reproducible de Bajo Costo:** Arquitectura contenerizada con Docker Compose y PostgreSQL que facilita su replicación en otras juntas de vecinos o municipalidades.
