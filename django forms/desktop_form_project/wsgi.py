# Copyright (c) 2026 Ankan Ghosh
# All rights reserved.

"""
WSGI config for desktop_form_project project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'desktop_form_project.settings')

application = get_wsgi_application()
