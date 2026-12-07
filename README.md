# Sistema Escolar — Backend (Django REST Framework)

Proyecto final de **Desarrollo de Aplicaciones Web** (BUAP, FCC — Otoño 2026).
API REST del Sistema Escolar: autenticación con token, roles (administrador, maestro, alumno), CRUD de usuarios y estadísticas para las gráficas.

- **API en producción:** https://TU-BACKEND.onrender.com
- **Frontend en producción:** https://TU-FRONTEND.vercel.app
- **Repositorio del frontend:** https://github.com/TU-USUARIO/app-escolar-frontend

> Plan gratuito de Render: tras un rato sin uso el servicio se suspende y la **primera petición tarda alrededor de 1 minuto**.

## Credenciales de prueba (producción)

| Rol | Correo (username) | Contraseña |
|---|---|---|
| Administrador | `admin.prueba@sistemaescolar.mx` | `CAMBIA-ESTO` |
| Maestro | `maestro.prueba@sistemaescolar.mx` | `CAMBIA-ESTO` |
| Alumno | `alumno.prueba@sistemaescolar.mx` | `CAMBIA-ESTO` |

## Tecnologías

Python 3.12 · Django 5.0.2 · Django REST Framework 3.16.1 · django-cors-headers · django-filter.
Local: MySQL (XAMPP) con PyMySQL. Producción: PostgreSQL (Neon), gunicorn, whitenoise y dj-database-url.

## Endpoints

Autenticación: cabecera `Authorization: Bearer <token>` (el token se obtiene en `/login/`).

| Método y ruta | Descripción | Quién | Respuestas |
|---|---|---|---|
| `POST /login/` | Inicia sesión (`username` = correo, `password`) | Público | 200, 400 |
| `GET /logout/` | Cierra sesión | Con sesión | 200 |
| `GET /verificar-sesion/` | Valida que el token siga vigente | Con sesión | 200, 401 |
| `POST /admin/` | Registra administrador | Público | 201, 400 |
| `GET /admin/?id=` | Consulta un administrador | Admin | 200, 400, 403, 404 |
| `PUT /admin/` | Actualiza administrador | Admin | 200, 400, 403, 404 |
| `PATCH /admin/` | Desactiva administrador (`is_active: false`) | Admin | 200, 400, 403, 404 |
| `GET /lista-admins/` | Lista administradores | Con sesión | 200, 401 |
| `POST /maestros/` | Registra maestro | Público | 201, 400 |
| `GET /maestros/?id=` · `PUT` · `DELETE ?id=` | Consulta, edita, elimina maestro | Admin o el propio maestro | 200, 400, 403, 404 |
| `GET /lista-maestros/` | Lista maestros | Con sesión | 200, 401 |
| `POST /alumnos/` | Registra alumno | Público | 201, 400 |
| `GET /alumnos/?id=` · `PUT` · `DELETE ?id=` | Consulta, edita, elimina alumno | Admin o el propio alumno | 200, 400, 403, 404 |
| `GET /lista-alumnos/` | Lista alumnos | Con sesión | 200, 401 |
| `GET /estadisticas/` | Datos agregados para las gráficas | Admin o maestro | 200, 401, 403 |

Ejemplo de respuesta de `/estadisticas/`:

```json
{
  "usuarios_por_rol": { "administradores": 1, "maestros": 3, "alumnos": 5 },
  "materias_mas_impartidas": [{ "etiqueta": "Aplicaciones Web", "total": 2 }],
  "maestros_por_area": [{ "etiqueta": "Ciencia de Datos", "total": 2 }],
  "alumnos_por_edad": [{ "etiqueta": "18-20", "total": 3 }]
}
```

## Ejecutar en local (Windows, PowerShell)

1. Iniciar **MySQL** en XAMPP y crear la base `sistema_escolar_db` en phpMyAdmin.
2. Revisar `my.cnf` (base, usuario y contraseña de tu MySQL local).
3. Crear y activar el entorno virtual e instalar dependencias:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

La API queda en http://127.0.0.1:8000

Sin la variable `DATABASE_URL` el proyecto se considera en **desarrollo**: usa MySQL con `my.cnf`, `DEBUG=True` y una clave de desarrollo.

## Variables de entorno (producción)

Se configuran en el panel de Render; **nunca** se suben al repositorio (ver `.env.example`).

| Variable | Uso |
|---|---|
| `SECRET_KEY` | Clave secreta de Django (larga y aleatoria) |
| `DATABASE_URL` | Cadena de conexión de PostgreSQL en Neon |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | Dominio del backend, p. ej. `tu-backend.onrender.com` |
| `CORS_ALLOWED_ORIGINS` | URL del frontend, p. ej. `https://tu-frontend.vercel.app` (sin `/` final) |

## Despliegue (Render + Neon)

- **Base de datos:** PostgreSQL gratuito en Neon.
- **Servicio web en Render:**
  - Build Command: `bash build.sh` (instala dependencias, ejecuta `collectstatic` y `migrate`).
  - Start Command: `gunicorn sistema_escolar_backend_final.wsgi:application`
  - Versión de Python: 3.12 (archivo `.python-version`).

## Estructura principal

```
sistema_escolar_backend_final/
  models.py        Administradores, Maestros, Alumnos y BearerTokenAuthentication
  serializers.py   serializadores de usuarios y perfiles
  urls.py          rutas del API
  settings.py      configuración (lee variables de entorno en producción)
  views/
    auth.py             login, logout, verificar sesión
    administradores.py  CRUD de administradores
    maestros.py         CRUD de maestros
    alumnos.py          CRUD de alumnos
    graficas.py         estadísticas para las gráficas
    comun.py            funciones comunes (roles, validaciones, fechas)
```

## Declaración de uso de inteligencia artificial

Se utilizó **Claude (Anthropic)** como asistente para: comparar el proyecto con las guías del curso, explicar y depurar errores, preparar la configuración de producción (variables de entorno, PostgreSQL, gunicorn, whitenoise) y redactar esta documentación. Todo el código fue revisado, ejecutado y probado por el equipo. No se compartieron con la IA claves, contraseñas, cadenas de conexión ni archivos `.env`.

## Equipo

- Dulce María Hernández Cervantes
- Anna Yuruen Centeno Gámez
