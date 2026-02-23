#!/usr/bin/env python
# shebang — це спеціальний рядок на самому початку скриптового файлу, який починається з символів #!.
# це інструкція для операційної системи (Linux, macOS, BSD тощо), яка каже:
# коли цей файл запускають як програму (наприклад, ./myscript.py), треба використати саме цей інтерпретатор, щоб його виконати

# — це символ коментаря, тому Python (або будь-яка інша мова) цей рядок просто ігнорує.
# але ядро ОС дивиться на перші два байти файлу, і якщо бачить #! — розуміє: це не бінарний файл, а скрипт, і треба запустити програму, яка вказана після цих символів
# це каже системі: запусти цей файл за допомогою інтерпретатора python, який знайдеш у PATH

# без шибангу доведеться запускати скрипт явно, наприклад:
# python manage.py runserver

# Windows не використовує цю механіку

"""
Command-line utility for administrative tasks.
# For more information about this file, visit
# https://docs.djangoproject.com/en/2.1/ref/django-admin/
"""

import os
# модуль os — потрібен для роботи з змінними оточення (environment variables)

import sys
# модуль sys — потрібен для доступу до аргументів командного рядка (sys.argv)

if __name__ == '__main__':
    os.environ.setdefault(
        'DJANGO_SETTINGS_MODULE',
        'DjangoWebProject1.settings')
    # встановлюється змінна оточення DJANGO_SETTINGS_MODULE, якщо вона ще не встановлена.
    # саме ця змінна каже Django, де шукати файл налаштувань проєкту.
    # в нашому випадку — це модуль settings.py у папці DjangoWebProject1

    try:
        # імпорт головної функції для виконання команд Django
        from django.core.management import execute_from_command_line

    except ImportError as exc:
        # якщо імпорт не вдався (найчастіше — Django не встановлений або не в активному оточенні)
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # якщо імпорт пройшов успішно — запускається Django-командний рядок
    execute_from_command_line(sys.argv)
    # всі аргументи командного рядка (sys.argv) передаються у функцію Django.
    # саме тут виконуються команди типу:
    #   python manage.py runserver
    #   python manage.py migrate
    #   python manage.py startapp blog
    #   python manage.py createsuperuser тощо