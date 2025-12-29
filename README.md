# Technical Test - FastAPI Backend

API REST completa con autenticación JWT, CRUD de tareas y paginación, construida con FastAPI, SQLAlchemy y PostgreSQL.

## 🚀 Tecnologías Utilizadas

- **Python 3.11.8**
- **FastAPI** - Framework web moderno y rápido
- **SQLAlchemy** - ORM para manejo de base de datos
- **PostgreSQL 15** - Base de datos relacional
- **Alembic** - Migraciones de base de datos
- **JWT (python-jose)** - Autenticación con tokens
- **Bcrypt (passlib)** - Hash seguro de contraseñas
- **Pydantic** - Validación de datos
- **Docker Compose** - Contenedor para PostgreSQL

## 📁 Arquitectura del Proyecto

```
technical-test-fastapi/
├── app/
│   ├── api/
│   │   ├── deps.py              # Dependencias (DB, Auth)
│   │   └── v1/
│   │       ├── auth.py          # Endpoints de autenticación
│   │       └── tasks.py         # Endpoints de tareas (CRUD)
│   ├── core/
│   │   ├── config.py            # Configuración y variables de entorno
│   │   ├── security.py          # JWT y hash de contraseñas
│   │   └── exceptions.py        # Excepciones personalizadas
│   ├── db/
│   │   ├── base.py              # Base declarativa de SQLAlchemy
│   │   ├── session.py           # Sesión de base de datos
│   │   └── init_db.py           # Inicialización y seeds
│   ├── models/
│   │   ├── user.py              # Modelo de usuario
│   │   └── task.py              # Modelo de tarea
│   ├── schemas/
│   │   ├── user.py              # Schemas Pydantic de usuario
│   │   ├── task.py              # Schemas Pydantic de tarea
│   │   └── token.py             # Schemas de autenticación
│   ├── services/
│   │   ├── auth_service.py      # Lógica de negocio de auth
│   │   └── task_service.py      # Lógica de negocio de tareas
│   └── main.py                  # Punto de entrada de la aplicación
├── alembic/                     # Migraciones de base de datos
├── .env                         # Variables de entorno (no commitear)
├── .env.example                 # Ejemplo de variables de entorno
├── docker-compose.yml           # Configuración de PostgreSQL
├── requirements.txt             # Dependencias de Python
└── README.md
```

## 🔧 Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/technical-test-fastapi.git
cd technical-test-fastapi
```

### 2. Crear entorno virtual

```bash
python3.11 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Copiar el archivo de ejemplo y ajustar si es necesario:

```bash
cp .env.example .env
```

**Variables de entorno importantes:**

```env
# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=technical_test
DB_USER=postgres
DB_PASSWORD=postgres

# Security (CAMBIAR EN PRODUCCIÓN)
SECRET_KEY=your-secret-key-change-this-in-production-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Initial User (creado automáticamente)
INITIAL_USER_EMAIL=admin@example.com
INITIAL_USER_PASSWORD=admin123
```

### 5. Levantar PostgreSQL con Docker

```bash
docker-compose up -d
```

Verificar que el contenedor esté corriendo:

```bash
docker ps
```

### 6. Ejecutar migraciones

```bash
# Crear la migración inicial
alembic revision --autogenerate -m "Initial migration"

# Aplicar las migraciones
alembic upgrade head
```

### 7. Inicializar base de datos (usuario inicial + seeds)

```bash
python -c "from app.db.session import SessionLocal; from app.db.init_db import init_db; db = SessionLocal(); init_db(db); db.close()"
```

### 8. Ejecutar la aplicación

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

La API estará disponible en: **http://localhost:8000**

Documentación interactiva en: **http://localhost:8000/docs**

## 📚 Endpoints de la API

### Autenticación

#### POST /api/v1/auth/login
Autenticar usuario y obtener token JWT.

**Request:**
```json
{
  "email": "admin@example.com",
  "password": "admin123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Tareas (requieren autenticación)

Todos los endpoints de tareas requieren el header:
```
Authorization: Bearer {token}
```

#### POST /api/v1/tasks/
Crear una nueva tarea.

**Request:**
```json
{
  "title": "Completar documentación",
  "description": "Escribir README completo",
  "status": "pending"
}
```

**Response:**
```json
{
  "id": 1,
  "title": "Completar documentación",
  "description": "Escribir README completo",
  "status": "pending",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null
}
```

#### GET /api/v1/tasks/
Obtener lista paginada de tareas.

**Query Parameters:**
- `page` (default: 1) - Número de página
- `page_size` (default: 10, max: 100) - Items por página
- `status` (optional) - Filtrar por estado: pending, in_progress, done

**Response:**
```json
{
  "items": [
    {
      "id": 1,
      "title": "Completar documentación",
      "description": "Escribir README completo",
      "status": "pending",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": null
    }
  ],
  "total": 10,
  "page": 1,
  "page_size": 10,
  "total_pages": 1
}
```

#### GET /api/v1/tasks/{task_id}
Obtener una tarea específica.

#### PUT /api/v1/tasks/{task_id}
Actualizar una tarea.

**Request:**
```json
{
  "title": "Documentación completa",
  "status": "done"
}
```

#### DELETE /api/v1/tasks/{task_id}
Eliminar una tarea.

**Response:** 204 No Content

## 🧪 Ejemplos de Uso con cURL

### 1. Login y obtener token

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

Guardar el token de la respuesta:

```bash
export TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### 2. Crear una tarea

```bash
curl -X POST "http://localhost:8000/api/v1/tasks/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Nueva tarea",
    "description": "Descripción de la tarea",
    "status": "pending"
  }'
```

### 3. Listar tareas (con paginación)

```bash
curl -X GET "http://localhost:8000/api/v1/tasks/?page=1&page_size=10" \
  -H "Authorization: Bearer $TOKEN"
```

### 4. Filtrar tareas por estado

```bash
curl -X GET "http://localhost:8000/api/v1/tasks/?status=pending" \
  -H "Authorization: Bearer $TOKEN"
```

### 5. Obtener una tarea específica

```bash
curl -X GET "http://localhost:8000/api/v1/tasks/1" \
  -H "Authorization: Bearer $TOKEN"
```

### 6. Actualizar una tarea

```bash
curl -X PUT "http://localhost:8000/api/v1/tasks/1" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress"
  }'
```

### 7. Eliminar una tarea

```bash
curl -X DELETE "http://localhost:8000/api/v1/tasks/1" \
  -H "Authorization: Bearer $TOKEN"
```

## 🔐 Seguridad

### Autenticación JWT
- Tokens firmados con HS256
- Expiración configurable (default: 30 minutos)
- Secret key en variable de entorno (debe cambiarse en producción)

### Hash de Contraseñas
- Bcrypt con salt automático
- Costo de hash configurable
- Contraseñas nunca almacenadas en texto plano

### Protección de Endpoints
- Todos los endpoints de tareas requieren autenticación
- Validación automática de token en cada request
- Respuesta 401 para tokens inválidos o expirados

## 💾 Base de Datos

### Modelo de Datos

#### User
```python
- id: Integer (PK)
- email: String (unique, indexed)
- hashed_password: String
- created_at: DateTime
- updated_at: DateTime
```

#### Task
```python
- id: Integer (PK)
- title: String(255) (required)
- description: Text (optional)
- status: Enum (pending/in_progress/done)
- created_at: DateTime
- updated_at: DateTime
```

### Índices

**Decisión de indexación:**

1. **users.email** - Índice único para búsquedas rápidas durante login
2. **tasks.id** - Índice de clave primaria automático
3. **tasks.status + tasks.created_at** - Índice compuesto para filtrado y ordenamiento eficiente

**Justificación:**
- El índice en `email` es crítico para el rendimiento del login
- El índice compuesto en `status` + `created_at` optimiza las consultas más comunes: listar tareas filtradas por estado y ordenadas por fecha

### Migraciones

Las migraciones se manejan con Alembic:

```bash
# Crear nueva migración
alembic revision --autogenerate -m "descripción"

# Aplicar migraciones
alembic upgrade head

# Revertir última migración
alembic downgrade -1
```

## 🌱 Datos Iniciales

### Usuario Inicial
Se crea automáticamente al ejecutar `init_db.py`:

- **Email:** admin@example.com
- **Password:** admin123

### Seed de Tareas
Se incluyen 4 tareas de ejemplo para pruebas.

## 📋 Manejo de Errores

La API maneja los siguientes códigos HTTP:

- **200 OK** - Operación exitosa
- **201 Created** - Recurso creado exitosamente
- **204 No Content** - Eliminación exitosa
- **400 Bad Request** - Datos inválidos
- **401 Unauthorized** - Credenciales inválidas o token expirado
- **404 Not Found** - Recurso no encontrado
- **422 Unprocessable Entity** - Error de validación de Pydantic

## 🚀 Despliegue

### Detener servicios

```bash
# Detener la aplicación
# Ctrl+C en la terminal donde corre uvicorn

# Detener PostgreSQL
docker-compose down

# Detener y eliminar volúmenes
docker-compose down -v
```

### Reiniciar servicios

```bash
docker-compose up -d
uvicorn app.main:app --reload
```

## 🧪 Testing

La aplicación incluye datos de seed para pruebas. Puedes usar:

1. **Swagger UI** - http://localhost:8000/docs
2. **ReDoc** - http://localhost:8000/redoc
3. **cURL** - Ver ejemplos arriba
4. **Postman/Insomnia** - Importar los ejemplos de cURL

## 🎯 Decisiones Técnicas y Trade-offs

### Arquitectura
- **Elegido:** Arquitectura en capas (api, services, models, schemas)
- **Trade-off:** Más archivos pero mejor separación de responsabilidades
- **Justificación:** Facilita testing, mantenimiento y escalabilidad

### Autenticación
- **Elegido:** JWT con Bearer tokens
- **Trade-off:** Tokens no revocables vs simplicidad
- **Justificación:** Para el alcance de la prueba, JWT es suficiente. En producción se podría implementar una blacklist de tokens

### Base de Datos
- **Elegido:** PostgreSQL en Docker
- **Trade-off:** Requiere Docker vs SQLite que no lo necesita
- **Justificación:** PostgreSQL es producción-ready y el requerimiento especifica usarlo

### Paginación
- **Elegido:** Offset-based pagination
- **Trade-off:** No óptimo para datasets muy grandes vs simplicidad
- **Justificación:** Fácil de implementar y suficiente para el alcance de la prueba

### Validación
- **Elegido:** Pydantic schemas separados para cada operación
- **Trade-off:** Más código vs mayor control
- **Justificación:** Permite validaciones específicas por endpoint (ej: TaskCreate vs TaskUpdate)

## 📝 Notas Adicionales

- Los tokens JWT expiran en 30 minutos (configurable)
- El límite máximo de paginación es 100 items por página
- Las contraseñas deben cambiarse en producción
- El SECRET_KEY debe ser una cadena aleatoria de al menos 32 caracteres en producción

## 👨‍💻 Autor

Desarrollado como prueba técnica para demostrar conocimientos en:
- FastAPI y desarrollo de APIs REST
- Autenticación JWT y seguridad
- SQLAlchemy y PostgreSQL
- Arquitectura de software backend
- Documentación técnica

## 📄 Licencia

Este proyecto es parte de una prueba técnica y está disponible para fines educativos.