import os
from pathlib import Path
from dotenv import load_dotenv

# Определение базовой директории проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Загрузка переменных окружения из файла .env
load_dotenv(BASE_DIR / '.env')

# Безопасность: получение секретного ключа и режима отладки из .env
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'django-insecure-local-development-key-12345')
DEBUG = os.getenv('DJANGO_DEBUG', 'False') == 'True'

# Включаем отладку принудительно, если в .env пусто, чтобы видеть точные ошибки вместо 500
if os.getenv('DJANGO_DEBUG') is None:
    DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# Определение установленных приложений
INSTALLED_APPS = [
    'jazzmin',  # Должен быть строго выше admin
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_extensions',
    # Наше приложение завода стройматериалов
    'materials.apps.MaterialsConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            BASE_DIR / 'templates',      # глобальные шаблоны (base.html, includes)
            BASE_DIR / 'materials',      # чтобы Django видел папку front внутри materials
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


# Конфигурация локальной базы данных SQLite
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Валидация паролей
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# Интернационализация (Переведено на русский язык)
LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True


# Настройка Статических файлов (CSS, JS, Логотипы дизайна)
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Настройка Медиа файлов (Изображения стройматериалов, загружаемые в БД)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'


# Тип первичного ключа по умолчанию
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Настройки панели JAZZMIN
JAZZMIN_SETTINGS = {
    "site_title": "Администрация СтройМатЗавод",
    "site_header": "СтройМатЗавод",
    "site_brand": "🏗️ СтройМатЗавод",
    "welcome_sign": "Добро пожаловать в систему управления заводом!",
    "copyright": "Завод Стройматериалов ООО",
    "search_model": ["materials.Product"],
    "user_avatar": None,
    "topmenu_links": [
        {"name": "Главная сайта", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"apps": ["materials"]},
    ],
    "show_sidebar": True,
    "navigation_expanded": True,
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.Group": "fas fa-users",
        "materials.Role": "fas fa-user-tag",
        "materials.UserProfile": "fas fa-user-tie",
        "materials.Category": "fas fa-folder",
        "materials.Manufacturer": "fas fa-industry",
        "materials.Product": "fas fa-cubes",
        "materials.Warehouse": "fas fa-warehouse",
        "materials.Stock": "fas fa-boxes",
        "materials.Review": "fas fa-comment-dots",
        "materials.Cart": "fas fa-shopping-cart",
        "materials.CartItem": "fas fa-shopping-basket",
    },
    "order_with_respect_to": [
        "materials.Product", 
        "materials.Category", 
        "materials.Warehouse", 
        "materials.Stock",
        "materials.Cart"
    ],
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-darker",
    "accent": "accent-orange",
    "navbar": "navbar-dark",
    "no_navbar_border": True,
    "navbar_fixed": True,
    "layout_fixed": True,
    "sidebar": "sidebar-dark-warning",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "flatly",
    "theme_mode": "auto", 
    "button_classes": {
        "primary": "btn-outline-primary",
        "secondary": "btn-outline-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    }
}