"""Render/Neon settings, isolated from local evaluation environments."""
from .settings import *
import dj_database_url

DEBUG = False
SECRET_KEY = os.environ['HOSTED_SECRET_KEY']
DATABASES = {'default': dj_database_url.parse(os.environ['DATABASE_URL'], conn_max_age=0, ssl_require=True)}
DATABASES['default']['DISABLE_SERVER_SIDE_CURSORS'] = True
ALLOWED_HOSTS = [os.environ['RENDER_EXTERNAL_HOSTNAME'], 'localhost', '127.0.0.1', 'testserver']
CSRF_TRUSTED_ORIGINS = ['https://' + os.environ['RENDER_EXTERNAL_HOSTNAME']]
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = True
SECURE_REDIRECT_EXEMPT = [r'^health/?$', r'^healthz/?$']
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
if 'whitenoise.middleware.WhiteNoiseMiddleware' not in MIDDLEWARE:
    MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STORAGES = {'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'}, 'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage'}}

# Public shortcuts submit to Django's existing login view; permissions are unchanged.
from copy import deepcopy
PUBLIC_DEMO_LOGIN_PASSWORD = os.environ['CAREFLOW_DEMO_PASSWORD']
TEMPLATES = deepcopy(TEMPLATES)
TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates' / 'hosted']
TEMPLATES[0]['OPTIONS']['context_processors'].append('careflow.core.public_demo.context')
