"""
WSGI config for DjangoWebProject1 project.

This module contains the WSGI application used by Django's development server
and any production WSGI deployments. It should expose a module-level variable
named ``application``. Django's ``runserver`` and ``runfcgi`` commands discover
this application via the ``WSGI_APPLICATION`` setting.

Usually you will have the standard Django WSGI application here, but it also
might make sense to replace the whole Django WSGI application with a custom one
that later delegates to the Django one. For example, you could introduce WSGI
middleware here, or combine a Django application with an application of another
framework.

For more information, visit
https://docs.djangoproject.com/en/2.1/howto/deployment/wsgi/
"""
# точка входу для wsgi-серверів (розробка + продакшен)

import os

from django.core.wsgi import get_wsgi_application
# фабрична функція, яка створює готовий wsgi-об'єкт для django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'DjangoWebProject1.settings')
# змінна оточення DJANGO_SETTINGS_MODULE, якщо її ще немає
# саме вона каже django, де лежить файл settings.py цього проєкту
# без цього django не знатиме, які налаштування використовувати

# This application object is used by any WSGI server configured to use this
# file. This includes Django's development server, if the WSGI_APPLICATION
# setting points here.

# змінна application нижче — це і є той об'єкт,
# який шукають усі wsgi-сервери (gunicorn, uWSGI, mod_wsgi, runserver тощо)

application = get_wsgi_application()
# створюється wsgi-додаток (callable) за допомогою фабрики django
# саме цю змінну application і бачить сервер, коли запускає проєкт
# наприклад: gunicorn DjangoWebProject1.wsgi:application