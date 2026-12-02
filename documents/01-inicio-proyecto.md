# 01. Documento de Inicio de Proyecto

- **Proyecto:** Sistema Integral para Unidad Territorial (SUT)
- **Repositorio:** `https://github.com/SebastianIPL/Capstone_Junta_Vecinal`
- **Responsable / Desarrollador:** Sebastián Ignacio Parra Larco (`@SebastianIPL`)
- **Docente Evaluador:** Prof. Jorge Guzmán Bozo
- **Institución:** Duoc UC — Ingeniería en Informática (2026)

## 1. Antecedentes y Problema
Una comunidad territorial necesita coordinar trámites, información y solicitudes de sus residentes. La gestión manual o fragmentada en libros físicos dificulta centralizar avisos, emitir certificados de residencia oportunamente, evitar solapamientos en reservas de recintos y mantener trazabilidad de las acciones de la directiva.

## 2. Propósito y Objetivo General
Desarrollar un sistema web responsivo de apoyo a la gestión territorial con autenticación, atención de solicitudes y módulos operativos comunitarios (certificados con QR, reservas, proyectos, avisos y control de acceso simulado).

## 3. Objetivos Específicos
1. Incorporar gestión de residentes con validación de RUT chileno (Módulo 11) y roles diferenciados (`Residente`, `Guardia`, `Directiva`).
2. Facilitar la solicitud, validación directiva y descarga en PDF con código QR de certificados de residencia.
3. Habilitar reservas de espacios comunitarios con control de disponibilidad y consulta de proyectos vecinales.
4. Publicar avisos comunitarios con vigencia y enlaces de comunicación configurables.
5. Incorporar un flujo de guardia y portón simulado (llamada/SMS ficticios) y chat privado interno para demostración.
6. Documentar la instalación y operación reproducible con Docker y PostgreSQL.

## 4. Alcance
- **Incluye:** Plataforma Django modular (`residents`, `certificates`, `spaces`, `projects`, `bulletins`, `portal`), paneles de administración, comunicación comunitaria y funciones de seguridad simuladas.
- **Excluye:** Control físico de portón, envío real de SMS o llamadas telefónicas, integración con cámaras privadas o despliegue productivo con SLA comercial.

## 5. Interesados (Stakeholders)
| Interesado | Necesidad Principal |
| :--- | :--- |
| **Residente / Vecino** | Gestionar certificados, reservas, avisos y solicitudes de acceso desde un portal único. |
| **Directiva / Administración** | Revisar solicitudes, configurar recintos/portones, asignar guardias y publicar información. |
| **Guardia** | Atender solicitudes de acceso simuladas y responder consultas por chat privado. |
| **Desarrollador / Tutor** | Mantener, verificar y evaluar la solución técnica y documental. |
