from django.contrib import admin
from .models import Contact

# Registers Contact model so that it will be available on Django admin panel
admin.site.register(Contact)
