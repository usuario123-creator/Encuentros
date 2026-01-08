from django.contrib import admin
from .models import Rama, Torneo, Arbitro,Equipo, Encuentro, Lugar, Categoria

# Equipo con filtro por rama
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'rama', 'categoria')
    list_filter = ('rama', 'categoria')
    search_fields = ('nombre', 'rama__nombre') 

admin.site.register(Equipo, EquipoAdmin) 

class EncuentroAdmin(admin.ModelAdmin):
    list_display = ('id_encuentro', 'id_torneo', 'id_rama','categoria', 'equipo_local', 'equipo_visitante', 'lugar')
    list_filter = ('id_rama', 'categoria')   # Filtro por rama en encuentros
    search_fields = (
        'equipo_local__nombre',
        'equipo_visitante__nombre',
        'id_rama__nombre',
        'id_torneo__nombre',
    )

admin.site.register(Encuentro, EncuentroAdmin)

# admin.site.register(Equipo)
admin.site.register(Rama)
admin.site.register(Torneo)
admin.site.register(Arbitro)
# admin.site.register(Encuentro)
admin.site.register(Lugar)
admin.site.register(Categoria)

# Register your models here.

