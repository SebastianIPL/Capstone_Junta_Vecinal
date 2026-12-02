# Sistema Integral para Unidad Territorial (SUT) — Junta de Vecinos

Plataforma web modular desarrollada en **Python 3.13 / Django** para centralizar la gestión administrativa, territorial, de seguridad y comunicación comunitaria de una junta de vecinos (Ley N° 19.418).

## 1. Descripción del Proyecto
El sistema digitaliza los procesos operativos de la comunidad mediante siete aplicaciones desacopladas (`residents`, `certificates`, `spaces`, `projects`, `bulletins`, `portal` y `config`):
- **Gestión de Residentes y Roles:** Registro con validación algorítmica de RUT chileno (Módulo 11) y segregación de permisos entre **Residente**, **Guardia** y **Directiva**.
- **Certificados de Residencia con QR:** Solicitud en línea con respaldo domiciliario adjunto, aprobación directiva y emisión en memoria de PDF oficial con identificador único `UUIDv4` y código QR verificable.
- **Espacios Comunes y Reservas:** Catálogo multimedia con aforos y validación transaccional anti-solapamiento horario (`ORM clean()`).
- **Seguridad y Control de Portón (Simulación):** Solicitudes de apertura mediante llamada o SMS simulado (`GateAccessRequest`) con prevención de duplicados y panel operativo de guardia.
- **Comunicación Comunitaria:** Muro de avisos con vigencia programada, enlaces a grupos de WhatsApp, directorio de cámaras públicas y **chat privado interno** entre vecinos y guardias.

## 2. Metodología de Desarrollo Declarada
Este proyecto adopta un **enfoque iterativo e incremental de inspiración ágil (Scrumban / Kanban)** adaptado a desarrollo individual con hitos académicos de revisión. La declaración completa, justificación técnica y roles operativos se detallan en [`docs/02-metodologia.md`](docs/02-metodologia.md).

## 3. Arquitectura y Stack Tecnológico
- **Backend:** Python 3.13 + Django (MVT modular), Gunicorn, WhiteNoise, ReportLab, `qrcode`, Pillow.
- **Frontend:** HTML5 semántico + Tailwind CSS (*Mobile-First*).
- **Base de Datos:** PostgreSQL 16/17 (entorno Docker) y SQLite3 (desarrollo local).
- **Infraestructura:** Docker y Docker Compose (`Dockerfile`, `docker-compose.yml`, `requirements-docker.txt`).

## 4. Documentación del Proyecto (`/docs`)
Toda la documentación requerida por la pauta de evaluación se encuentra versionada y enlazada a continuación:

- **Proyecto y Metodología:**
  - [01. Documento de Inicio de Proyecto](docs/01-inicio-proyecto.md)
  - [02. Metodología Declarada y Justificada](docs/02-metodologia.md)
  - [03. Product Vision](docs/03-product-vision.md)
  - [04. Product Backlog](docs/04-product-backlog.md)
  - [05. Sprint Backlog](docs/05-sprint-backlog.md)
  - [06. Definition of Done (DoD)](docs/06-definition-of-done.md)
  - [07. Retrospectivas y Lecciones Técnicas](docs/07-retrospectivas.md)
- **Documentación Técnica y Calidad:**
  - [08. Arquitectura del Sistema](docs/08-arquitectura.md)
  - [09. Diagramas UML y Flujos](docs/09-diagramas-uml.md)
  - [10. Requisitos No Funcionales (RNF)](docs/10-requisitos-no-funcionales.md)
  - [11. Plan de Pruebas y Matriz de Verificación (160 Casos + Regresión Docker)](docs/11-plan-de-pruebas.md)
  - [12. Propuesta de Innovación](docs/12-innovacion.md)
  - [13. Manual Técnico e Instalación](docs/13-manual-tecnico.md)

## 5. Guía Rápida de Instalación y Ejecución

### Opción A: Con Docker Compose (PostgreSQL + Gunicorn)
```bash
git clone https://github.com/SebastianIPL/Capstone_Junta_Vecinal.git
cd Capstone_Junta_Vecinal
cp .env.example .env
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```
Acceder en `http://127.0.0.1:8000/`.

### Opción B: Entorno Local (Python)
```bash
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 6. Autoría
- **Desarrollador:** Sebastián Ignacio Parra Larco (`@SebastianIPL`)
- **Docente Guía:** Prof. Jorge Guzmán Bozo — Duoc UC (Proyecto Capstone 2026)
