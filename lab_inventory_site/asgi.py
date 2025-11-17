"""ASGI config for lab_inventory_site project."""
from __future__ import annotations

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lab_inventory_site.settings")

application = get_asgi_application()