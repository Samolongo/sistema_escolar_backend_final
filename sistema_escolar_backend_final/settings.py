import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def lista_entorno(nombre):
    # Convierte "a.com,b.com" en ["a.com", "b.com"] (ignora espacios y vacíos)
    return [v.strip() for v in os.environ.get(nombre, "").split(",") if v.strip()]


# DEBUG se activa solo si la variable DEBUG vale "True" (en tu laptop no hace falta definirla:
# si no existe DATABASE_URL asumimos que estamos en desarrollo local)
EN_PRODUCCION = bool(os.environ.get("DATABASE_URL"))
DEBUG = os.environ.get("DEBUG", "False" if EN_PRODUCCION else "True") == "True"

# La clave secreta NUNCA va en el repositorio: en producción se define como variable de entorno
SECRET_KEY = os.environ.get("SECRET_KEY")
if not SECRET_KEY:
    if EN_PRODUCCION:
        raise RuntimeError("Falta la variable de entorno SECRET_KEY")
    SECRET_KEY = "solo-para-desarrollo-local-no-usar-en-produccion"

ALLOWED_HOSTS = ["localhost", "127.0.0.1"] + lista_entorno("ALLOWED_HOSTS")
# Render define automáticamente el dominio del servicio en esta variable
RENDER_EXTERNAL_HOSTNAME = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_filters',                 # necesarios para los filtros de DRF
    'rest_framework',
    'rest_framework.authtoken',       # conserva soporte de tokens de DRF
    'corsheaders',                    # librería CORS actualizada
    'sistema_escolar_backend_final_final',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # sirve los archivos estáticos en producción
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',     # CORS debe ir antes de CommonMiddleware
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Configuración de CORS: define orígenes permitidos y quita CORS_ORIGIN_ALLOW_ALL
# En producción se agrega la URL del frontend (Vercel) con la variable CORS_ALLOWED_ORIGINS
CORS_ALLOWED_ORIGINS = ['http://localhost:4200'] + lista_entorno("CORS_ALLOWED_ORIGINS")
CSRF_TRUSTED_ORIGINS = lista_entorno("CORS_ALLOWED_ORIGINS")
CORS_ALLOW_CREDENTIALS = True

ROOT_URLCONF = 'sistema_escolar_backend_final_final.urls'


MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

STATIC_URL = "/static/"
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")  # collectstatic deja aquí los archivos
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'sistema_escolar_backend_final_final.wsgi.application'

if EN_PRODUCCION:
    # Producción: PostgreSQL en Neon. La cadena de conexión llega en la variable DATABASE_URL
    import dj_database_url
    DATABASES = {
        'default': dj_database_url.config(conn_max_age=600, ssl_require=True)
    }
else:
    # Desarrollo local: MySQL de XAMPP configurado en my.cnf
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'OPTIONS': {
                'read_default_file': os.path.join(BASE_DIR, "my.cnf"),
                'charset': 'utf8mb4',
            }
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_L10N = True
USE_TZ = True
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Render atiende por HTTPS a través de un proxy
if EN_PRODUCCION:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

REST_FRAMEWORK = {
    'COERCE_DECIMAL_TO_STRING': False,
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    # Bearer va primero: es el que define la cabecera WWW-Authenticate y hace que DRF responda 401 (y no 403) sin token o con token inválido
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'sistema_escolar_backend_final_final.models.BearerTokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    'DEFAULT_FILTER_BACKENDS': (
        'django_filters.rest_framework.DjangoFilterBackend',
    ),
}

# Muestra en los logs de Render el detalle de los errores 500 (no expone nada al navegador)
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {
        "django.request": {"handlers": ["console"], "level": "ERROR"},
    },
}
