# 13. Manual Técnico e Instalación

## 1. Requisitos del Sistema
- Python 3.13+
- Docker Desktop / Docker Engine + Docker Compose v2+
- Git

## 2. Variables de Entorno (`.env`)
Configurar las variables en un archivo `.env` en la raíz (nunca subirlo a Git):
```env
DEBUG=True
SECRET_KEY=cambiar-por-clave-secreta-segura
ALLOWED_HOSTS=127.0.0.1,localhost

# Base de datos PostgreSQL (Docker)
POSTGRES_DB=sut_db
POSTGRES_USER=sut_user
POSTGRES_PASSWORD=sut_password
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

## 3. Puesta en Marcha con Docker Compose
```bash
# 1. Construir e iniciar contenedores
docker compose up -d --build

# 2. Verificar estado y migraciones
docker compose ps
docker compose exec web python manage.py migrate

# 3. Crear superusuario administrador
docker compose exec web python manage.py createsuperuser
```

## 4. Puesta en Marcha en Entorno Local (Sin Docker)
```bash
python -m venv venv
# En Windows PowerShell:
.\venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
