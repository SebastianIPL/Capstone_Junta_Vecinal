# Sistema Integral para Unidad Territorial (SUT)

### Plataforma de gestión comunitaria para juntas de vecinos

Proyecto Capstone de **Ingeniería en Informática — Duoc UC, 2026**.

Sistema web desarrollado con Python y Django para centralizar procesos administrativos, trámites comunitarios, comunicaciones y funciones de seguridad de una junta de vecinos en Chile.

El proyecto toma como contexto la Ley N.º 19.418 sobre juntas de vecinos y demás organizaciones comunitarias.

---

## 1. Descripción del proyecto

El Sistema Integral para Unidad Territorial (SUT) busca facilitar la gestión de organizaciones comunitarias mediante una plataforma digital con acceso diferenciado según el rol de cada usuario.

Su propósito es reducir la dependencia de trámites presenciales, mejorar el seguimiento de solicitudes y ofrecer herramientas de administración para la directiva.

El sistema incorpora funcionalidades para residentes, guardias y personal administrativo.

## 2. Funcionalidades principales

### Gestión de residentes

- Registro de usuarios con validación de RUT chileno.
- Inicio y cierre de sesión.
- Gestión de solicitudes de registro.
- Control de acceso según roles y permisos.

### Certificados de residencia

- Solicitud digital de certificados.
- Adjuntar antecedentes de respaldo.
- Revisión y aprobación por la directiva.
- Generación de documentos PDF.
- Firma institucional y código QR de verificación.

### Reserva de espacios comunitarios

- Consulta de espacios disponibles.
- Información de capacidad, imágenes y características.
- Solicitud de reservas.
- Validación de conflictos de horarios.
- Administración de solicitudes desde el panel directivo.

### Noticias y avisos

- Publicación de anuncios comunitarios.
- Incorporación de texto e imágenes.
- Clasificación según urgencia.
- Configuración de vigencia de las publicaciones.
- Gestión de contenido por usuarios autorizados.

### Comunicación comunitaria

- Administración de enlaces a grupos de WhatsApp.
- Creación y modificación de grupos desde el sistema.
- Acceso a diferentes canales comunitarios.
- Chat interno entre residentes y guardias.

### Cámaras de seguridad

- Visualización de cámaras públicas compatibles mediante URL.
- Administración de cámaras disponibles.
- Incorporación y eliminación de enlaces por usuarios autorizados.

### Control de portón y guardias

- Registro y administración de portones.
- Solicitudes de apertura mediante llamada o SMS simulado.
- Seguimiento de solicitudes.
- Panel de atención para guardias.
- Gestión de usuarios con rol de guardia.

**Importante:** el control de portón funciona en modo de simulación. No realiza aperturas físicas ni envía SMS o llamadas reales.

### Gestión de directiva y administradores

- Administración de usuarios con cargos directivos.
- Asignación y revocación de permisos administrativos.
- Restricciones para operaciones sensibles.
- Registro histórico de cambios de cargos.
- Control de acceso a funciones de administración.

## 3. Tecnologías utilizadas

| Componente | Tecnología |
|---|---|
| Lenguaje | Python 3.13 |
| Framework | Django |
| Frontend | HTML5, CSS3, Tailwind CSS |
| Base de datos | PostgreSQL y SQLite |
| Servidor de aplicación | Gunicorn |
| Contenedores | Docker y Docker Compose |
| Archivos estáticos | WhiteNoise |
| Documentos | PDF y códigos QR |
| Control de versiones | Git y GitHub |

## 4. Arquitectura del sistema

El proyecto utiliza la arquitectura MVT (Modelo–Vista–Plantilla) de Django y organiza sus funcionalidades en módulos independientes.

**Aplicaciones principales:**

- `residents`: residentes, registro y autenticación.
- `certificates`: certificados de residencia.
- `spaces`: espacios y reservas.
- `projects`: módulo de proyectos comunitarios.
- `bulletins`: noticias y anuncios.
- `portal`: dashboard, directiva, comunicación y seguridad.

El paquete `config` contiene la configuración general del proyecto.

La infraestructura permite trabajar con SQLite en desarrollo local y PostgreSQL en un entorno Docker.

## 5. Instalación y ejecución

### Requisitos previos

- Python 3.13.
- Git.
- Docker Desktop y Docker Compose, para ejecución mediante contenedores.

### Clonar el repositorio

```bash
git clone https://github.com/SebastianIPL/Capstone_Junta_Vecinal.git
cd Capstone_Junta_Vecinal
```

### Opción A — Docker

Configurar las variables de entorno según los archivos de configuración del proyecto.

```bash
docker compose up -d --build
docker compose exec web python manage.py migrate
```

Para crear un administrador, si todavía no existe:

```bash
docker compose exec web python manage.py createsuperuser
```

### Opción B — Entorno local

Crear un entorno virtual:

```bash
python -m venv venv
```

Activarlo en Windows:

```powershell
.\venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Aplicar migraciones:

```bash
python manage.py migrate
```

Iniciar el servidor:

```bash
python manage.py runserver
```

**Acceso local:** http://127.0.0.1:8000/

La configuración de variables de entorno y de base de datos debe ajustarse según el entorno utilizado.

## 6. Documentación técnica

El repositorio contiene documentación del desarrollo, metodología, arquitectura, requisitos y pruebas.

**Documentación metodológica**

- [Inicio del proyecto](docs/01-inicio-proyecto.md)
- [Metodología de desarrollo](docs/02-metodologia.md)
- [Visión del producto](docs/03-product-vision.md)
- [Product Backlog](docs/04-product-backlog.md)
- [Sprint Backlog](docs/05-sprint-backlog.md)
- [Definition of Done](docs/06-definition-of-done.md)
- [Retrospectivas](docs/07-retrospectivas.md)

**Documentación técnica**

- [Arquitectura](docs/08-arquitectura.md)
- [Diagramas UML](docs/09-diagramas-uml.md)
- [Requisitos no funcionales](docs/10-requisitos-no-funcionales.md)
- [Plan de pruebas](docs/11-plan-de-pruebas.md)
- [Innovación](docs/12-innovacion.md)
- [Manual técnico](docs/13-manual-tecnico.md)

**Documentación final del Capstone**

- [Informe técnico final](documents/SUT_Informe_Tecnico_Final_Actualizado_2026.docx)
- [Plan de pruebas actualizado](documents/SUT_Plan_Pruebas_Actualizado_Entrega_Final_2026.xlsx)
- [Presentación final de defensa](documents/SUT_Presentacion_Final.pptx)

## 7. Aseguramiento de calidad

El proyecto dispone de una matriz consolidada de pruebas organizada en:

- **160 casos funcionales**, con identificadores SUT-CP-001 a SUT-CP-160.
- **18 casos de regresión Docker**, con identificadores SUT-REG-001 a SUT-REG-018.

La matriz final registra los 178 casos como aprobados. Este estado documental debe distinguirse de la evidencia individual de ejecución y revalidación de cada prueba.

Las pruebas consideran autenticación, permisos, certificados, reservas, administración, comunicación y funcionamiento del sistema en contenedores.

## 8. Seguridad

El sistema incorpora autenticación de usuarios, permisos diferenciados según roles y mecanismos de validación para operaciones administrativas.

Antes de un despliegue público se requiere completar la configuración de producción, incluyendo HTTPS, protección de secretos, respaldos y controles de acceso a archivos privados.

## 9. Limitaciones y futuras mejoras

- Integración del portón con dispositivos reales.
- Implementación de pruebas automatizadas y CI/CD.
- Despliegue público seguro.
- Monitoreo y respaldo de información.
- Mejoras de accesibilidad y experiencia de usuario.
- Adaptación para múltiples organizaciones comunitarias.

## 10. Autoría

**Desarrollador:** Sebastián Ignacio Parra Larco  
**Carrera:** Ingeniería en Informática  
**Institución:** Duoc UC  
**Docente guía:** Prof. Jorge Guzmán Bozo  
**Año:** 2026

**Repositorio:** https://github.com/SebastianIPL/Capstone_Junta_Vecinal

---

*Sistema Integral para Unidad Territorial (SUT) — Tecnología al servicio de la comunidad.*