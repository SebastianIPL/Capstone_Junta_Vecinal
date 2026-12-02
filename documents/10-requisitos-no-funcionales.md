# 10. Requisitos No Funcionales (RNF)

| ID | Categoría | Requisito Verificable | Mecanismo Implementado |
| :--- | :--- | :--- | :--- |
| **RNF-01** | **Seguridad** | Las rutas protegidas rechazan accesos sin autenticación o permisos de rol. | Decoradores `@login_required` y `@user_passes_test` + verificación de grupos Django (`Guardia`, `Directiva`). |
| **RNF-02** | **Privacidad** | Documentos personales y conversaciones privadas no se exponen a terceros. | Validación de propietario en vistas de descarga de certificados y aislamiento de hilos en `GuardConversation`. |
| **RNF-03** | **Secretos** | Claves y credenciales no se versionan en Git y se cargan por entorno. | Archivo `.env` excluido en `.gitignore` y plantilla `.env.example` documentada. |
| **RNF-04** | **Integridad** | Entradas, unicidad de RUT/email y transiciones de estado validadas en servidor. | Algoritmo Módulo 11, restricciones `UNIQUE` en BD, validación `clean()` en reservas y bloqueo de duplicados en portón. |
| **RNF-05** | **Usabilidad** | Interfaz responsiva en escritorio y móviles con retroalimentación clara. | Maquetación *Mobile-First* con Tailwind CSS y banners explícitos de estado y simulación. |
| **RNF-06** | **Mantenibilidad** | Arquitectura modular por dominio y documentación técnica versionada. | Separación en apps Django cohesivas y carpeta `/docs` indexada en `README.md`. |
| **RNF-07** | **Portabilidad** | Instalación reproducible en entornos Linux mediante contenedores. | `Dockerfile`, `docker-compose.yml` y `requirements-docker.txt` con WhiteNoise para estáticos. |
| **RNF-08** | **Recuperación** | Persistencia de datos y archivos multimedia ante reinicio de contenedores. | Volúmenes Docker dedicados para PostgreSQL y carpeta `media/`. |
