"""
Django settings for DjangoWebProject1 project.

Based on by 'django-admin startproject' using Django 2.1.2.

For more information on this file, see
https://docs.djangoproject.com/en/2.1/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/2.1/ref/settings/
"""

import os
import posixpath

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
# BASE_DIR — це змінна, яка містить абсолютний шлях до кореневої папки проєкту
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Quick-start development settings - unsuitable for production
# поточні налаштування підходять для розробки, але не для продакшена
# See https://docs.djangoproject.com/en/2.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
# SECRET_KEY — це секретний ключ, який використовується Django для криптографічних операцій, таких як підписування сесій, токенів CSRF тощо
SECRET_KEY = 'a10fe7bc-5ea9-47f3-af14-51000efed9fb'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = [] # ALLOWED_HOSTS — це список доменів або IP-адрес, з яких дозволено обслуговувати цей Django-сайт. Порожній список означає, що сайт буде доступний лише з localhost

# Application references - це і є принцип "батарейки включені" — Django дає все готове для типового сайту
# https://docs.djangoproject.com/en/2.1/ref/settings/#std:setting-INSTALLED_APPS
INSTALLED_APPS = [
    # Add your apps here to enable them
    'django.contrib.admin',        # вбудована адмін-панель[](http://127.0.0.1:8000/admin/)
    'django.contrib.auth',         # система користувачів, логін, паролі, права доступу
    'django.contrib.contenttypes', # потрібна для зв'язків між моделями (наприклад GenericForeignKey)
    'django.contrib.sessions',     # сесії користувача (щоб пам'ятати, хто залогінений)
    'django.contrib.messages',     # система повідомлень (success/error/info після дій)
    'django.contrib.staticfiles',  # робота зі статичними файлами (CSS, JS, картинки)
]

# Middleware framework - це набір класів, які обробляють запити та відповіді на рівні фреймворку, до того як вони дійдуть до в'юх або після того, як вони повернуться з них
# https://docs.djangoproject.com/en/2.1/topics/http/middleware/
MIDDLEWARE = [
    # список middleware, які Django застосовує ПО ЧЕРЗІ до кожного запиту (request) і відповіді (response)
    # порядок дуже важливий: зверху вниз для request, знизу вгору для response

    'django.middleware.security.SecurityMiddleware',
    # додає заголовки безпеки (наприклад, X-Content-Type-Options, X-Frame-Options, Strict-Transport-Security тощо)
    # захищає від клікджекінгу, MIME-сніфінгу, XSS тощо
    # рекомендовано завжди залишати першим

    'django.contrib.sessions.middleware.SessionMiddleware',
    # додає підтримку сесій (cookies з sessionid)
    # дозволяє зберігати дані користувача між запитами (наприклад, хто залогінений)
    # без цього request.session не працюватиме

    'django.middleware.common.CommonMiddleware',
    # багато корисних дрібниць:
    # - переписує URL, додаючи/видаляючи слеш в кінці (якщо APPEND_SLASH=True)
    # - забороняє доступ до файлів типу .pyc, .py тощо (якщо DEBUG=False)
    # - додає заголовок Content-Length, якщо потрібно

    'django.middleware.csrf.CsrfViewMiddleware',
    # захист від CSRF-атак (Cross-Site Request Forgery)
    # додає приховане поле csrfmiddlewaretoken у форми (POST, PUT тощо)
    # перевіряє токен при надходженні запитів, які змінюють дані
    # дуже важливий для безпеки — не вимикати без вагомої причини!

    'django.contrib.auth.middleware.AuthenticationMiddleware',
    # додає до кожного запиту об'єкт request.user
    # якщо користувач авторизований — request.user — це об'єкт User
    # якщо ні — AnonymousUser
    # без цього login_required, @login_required, user.is_authenticated тощо не працюватимуть

    'django.contrib.messages.middleware.MessageMiddleware',
    # підтримка системи повідомлень (success, error, info, warning)
    # дозволяє додавати повідомлення через messages.success(request, "Збережено!")
    # і показувати їх на сторінці через {% if messages %} в шаблонах
    # зазвичай використовується разом з bootstrap/alert тощо

    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # захищає від клікджекінгу (clickjacking)
    # додає заголовок X-Frame-Options: SAMEORIGIN (або DENY) https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options
    # забороняє сайту бути вставленим у <iframe> на чужому сайті
    # дуже корисно для адмінки та форм з чутливими даними
]

ROOT_URLCONF = 'DjangoWebProject1.urls'

# Template configuration - налаштування шаблонів для рендерингу HTML-сторінок
# https://docs.djangoproject.com/en/2.1/topics/templates/
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # основний (і єдиний стандартний) бекенд шаблонів Django
        'DIRS': [],                                                    # список додаткових папок з шаблонами (наприклад, ['templates/'] для глобальних шаблонів)
        'APP_DIRS': True,                                              # шукати шаблони в папці templates/ кожного додатка з INSTALLED_APPS
        'OPTIONS': {
            'context_processors': [                                    # процесори контексту — додають змінні в шаблони автоматично
                'django.template.context_processors.debug',            # додає debug і sql_queries (якщо DEBUG=True)
                'django.template.context_processors.request',          # додає request у контекст (потрібно для {% url %}, csrf тощо)
                'django.contrib.auth.context_processors.auth',         # додає user і perms (користувач і його права)
                'django.contrib.messages.context_processors.messages', # додає messages (для виведення сповіщень)
            ],
        },
    },
]

# WSGI application - це точка входу для WSGI-серверів (наприклад, Gunicorn, uWSGI) для запуску Django-проєкту
# https://docs.djangoproject.com/en/2.1/howto/deployment/wsgi/
WSGI_APPLICATION = 'DjangoWebProject1.wsgi.application'

# WSGI — це стандарт Python (Web Server Gateway Interface), за яким веб-сервери (Gunicorn, uWSGI, mod_wsgi в Apache тощо) спілкуються з Python-додатками, такими як Django.
# application — це спеціальна функція (callable), яка приймає HTTP-запит (environ) і повертає відповідь (start_response + iterable).
# 'DjangoWebProject1.wsgi.application' — це шлях у Python-стилі до цієї функції:
# DjangoWebProject1 — назва проєкту (папка з settings.py, urls.py тощо)
# wsgi — файл wsgi.py у цій папці
# application — змінна в цьому файлі, яка і є тим callable

# Database
# https://docs.djangoproject.com/en/2.1/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Password validation
# https://docs.djangoproject.com/en/2.1/ref/settings/#auth-password-validators
# список валідаторів паролів. Django використовує їх автоматично, коли користувач
# створює обліковий запис, змінює пароль або скидає його (наприклад, через UserCreationForm, 
# PasswordChangeForm, createsuperuser тощо).
# цей список змушує Django перевіряти пароль на відповідність правилам безпеки — і видавати помилку, якщо пароль "слабкий".
AUTH_PASSWORD_VALIDATORS = [
   {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
        # перевіряє, чи пароль надто схожий на ім'я користувача, email, username тощо (забороняє "password123" якщо username "123")
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        # перевіряє мінімальну довжину пароля (за замовчуванням 8 символів; можна налаштувати 'min_length': 12 в OPTIONS)
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
        # перевіряє, чи пароль не входить у список 20 000+ найпоширеніших паролів (типу "123456", "qwerty", "password")
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
        # забороняє паролі, що складаються тільки з цифр (наприклад, "12345678" — не пройде)
    },
]

# Internationalization
# https://docs.djangoproject.com/en/2.1/topics/i18n/
LANGUAGE_CODE = 'uk-ua'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_L10N = True # дозволяє Django автоматично форматувати дати, числа та інші дані відповідно до локалі (українська локаль буде використовувати українські формати дат, чисел тощо)
USE_TZ = True # включає підтримку часових зон. Django буде зберігати дати в базі даних у UTC, а при виводі конвертувати їх у локальний час відповідно до TIME_ZONE або налаштувань користувача

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/2.1/howto/static-files/
STATIC_URL = '/static/'
STATIC_ROOT = posixpath.join(*(BASE_DIR.split(os.path.sep) + ['static'])) # posix - це модуль для роботи з шляхами у стилі Unix (з прямими слешами), незалежно від ОС, потрібно для правильного формування шляху до папки static
