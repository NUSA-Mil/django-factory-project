import os
from pathlib import Path
from dotenv import load_dotenv

# Определение базовой директории проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Загрузка переменных окружения из файла .env
load_dotenv(BASE_DIR / '.env')

# Безопасность: получение секретного ключа и режима отладки из .env
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY')
DEBUG = os.getenv('DJANGO_DEBUG', 'False') == 'True'

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# Определение установленных приложений
INSTALLED_APPS = [
    'jazzmin',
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
        # Указываем Django искать шаблоны в нашей корневой папке 'templates'
        'DIRS': [BASE_DIR / 'templates'],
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


# Конфигурация базы данных PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST'),
        'PORT': os.getenv('DB_PORT'),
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

# Функция-помощник для поиска аватара (добавьте её ПЕРЕД словарем JAZZMIN_SETTINGS)
def get_user_avatar(user):
    try:
        # Проверяем, есть ли у пользователя связанный профиль UserProfile
        if hasattr(user, 'profile') and user.profile.avatar:
            return user.profile.avatar.url
    except Exception:
        pass
    # Если профиля нет или аватар не загружен — отдаем стандартную иконку AdminLTE
    return '/static/vendor/adminlte/img/user2-160x160.jpg'

JAZZMIN_SETTINGS = {
    "site_title": "Администрация СтройМатЗавод",
    "site_header": "СтройМатЗавод",
    "site_brand": "🏗️ СтройМатЗавод",
    "welcome_sign": "Добро пожаловать в систему управления заводом!",
    "copyright": "Завод Стройматериалов ООО",
    "search_model": ["materials.Product"],
    
    # ИСПРАВЛЕНО: передаем функцию вместо строки, чтобы аватар подтягивался из UserProfile
    "user_avatar": get_user_avatar,

    "topmenu_links": [
        {"name": "Главная сайта", "url": "materials:home", "permissions": ["auth.view_user"]},
        {"name": "Каталог на сайте", "url": "materials:product_list"},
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
    
    # ИСПРАВЛЕНО: Удалена строка "dark_mode_theme": None
    # Вместо неё включаем корректный режим поддержки тем оформления:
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