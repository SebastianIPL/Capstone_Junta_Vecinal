# 06. Definition of Done (DoD)

Una Historia de Usuario o tarea técnica se considera terminada cuando cumple los siguientes criterios:

1. **Criterio Funcional:** Cumple los requisitos definidos e integra modelos, vistas, formularios y plantillas correspondientes.
2. **Control de Acceso y Seguridad:** Rutas protegidas verificadas contra usuarios anónimos y roles no autorizados (`Residente`, `Guardia`, `Directiva`).
3. **Validación de Datos:** Entradas validadas en servidor (`clean()` / formularios Django) con mensajes de error claros.
4. **Integridad de Entorno:** `python manage.py check` y migraciones ejecutadas sin errores; nombres de plantillas en minúsculas (`base.html`) compatibles con Linux.
5. **Transparencia en Simulaciones:** Las funciones de portón eléctrico y mensajería interna indican explícitamente su carácter de simulación/demostración sin hardware ni SMS reales.
6. **Seguridad del Repositorio:** Sin contraseñas ni claves privadas expuestas (`.env` excluido mediante `.gitignore`).
7. **Evidencia y Documentación:** Código versionado en GitHub con documentación y casos de prueba actualizados.
