# Copyright (c) 2026 Ankan Ghosh
# All rights reserved.

"""
ASGI config for desktop_form_project project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'desktop_form_project.settings')

application = get_asgi_application()
