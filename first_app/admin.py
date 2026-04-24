from django.contrib import admin
from .models import departamento,func,projeto,dependentes
# Register your models here.
admin.site.register(departamento)
admin.site.register(func)
admin.site.register(projeto)
admin.site.register(dependentes)
