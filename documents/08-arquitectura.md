# 08. Arquitectura del Sistema

## 1. Visión General
**SUT** es una aplicación web monolítica modular basada en **Django** (patrón MVT). En entorno contenerizado (`Docker Compose`), utiliza **Gunicorn** como servidor WSGI, **WhiteNoise** para servir archivos estáticos y **PostgreSQL** como motor de base de datos relacional.

## 2. Diagrama de Componentes
```mermaid
flowchart TB
  U[Usuario / Navegador] --> W[Servidor Web: Gunicorn + Django]
  W --> A[residents: Autenticación y Roles]
  W --> C[certificates: Certificados PDF + QR]
  W --> E[spaces: Espacios y Reservas Anti-Solapamiento]
  W --> P[projects: Proyectos Comunitarios]
  W --> B[bulletins: Avisos y Noticias]
  W --> O[portal: Cámaras, WhatsApp, Portón Simulado y Chat]
  A --> ORM[Django ORM]
  C --> ORM
  E --> ORM
  P --> ORM
  B --> ORM
  O --> ORM
  ORM --> DB[(PostgreSQL en Docker / SQLite Local)]
  C --> F[(Archivos y Respaldos Media)]
  B --> M[(Imágenes Multimedia)]
  W --> S[WhiteNoise / Archivos Estáticos]
```

## 3. Diagrama de Despliegue (Docker Compose)
```mermaid
flowchart LR
  Browser[Navegador Local] -->|HTTP 127.0.0.1:8000| Web[Contenedor web: Python 3.13 + Gunicorn]
  Web -->|Puerto 5432 Interno| DB[(Contenedor db: PostgreSQL)]
  Web --> Media[(Volumen media/)]
  Web --> Private[(Volumen private/)]
  DB --> Volume[(Volumen Persistente PostgreSQL)]
```

## 4. Estructura de Módulos del Repositorio
- `config/`: Configuración central, `settings.py` y enrutamiento raíz (`urls.py`).
- `residents/`: Modelo de usuario personalizado (`Resident`), validación de RUT Módulo 11, registro y gestión de grupos (`Guardia`, `Directiva`).
- `certificates/`: Solicitudes de residencia, respaldos domiciliarios y generación PDF con `ReportLab` + `qrcode`.
- `spaces/`: Catálogo de recintos comunitarios y validación horaria anti-solapamiento (`clean()`).
- `projects/`: Gestión y consulta de iniciativas comunitarias.
- `bulletins/`: Publicación de noticias y avisos con control de vigencia.
- `portal/`: Dashboard vecinal, panel de directiva, panel de guardia, simulación de portón (`Gate`, `GateAccessRequest`), chat privado (`GuardConversation`, `GuardMessage`), cámaras públicas y grupos WhatsApp.
- `Dockerfile`, `docker-compose.yml`, `requirements-docker.txt`: Definición reproducible de infraestructura.

## 5. Vista Gráfica de Arquitectura en 4 Capas
![Arquitectura en 4 Capas](diagramas/01_arquitectura_4_capas.png)
