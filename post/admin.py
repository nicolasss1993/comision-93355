from django.contrib import admin
from post.models import Post


#admin.site.register(Post)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Columnas visibles en el panel de admin
    list_display = ("titulo", "autor", "fecha_creacion", "fecha_modificacion")
    
    # Campo que funciona como link para entrar al registro
    list_display_links = ("titulo",)
    
    # Habilita la busqueda de registros con X campo
    search_fields = ("autor",)
    
    # Habilita los filtros laterales para estos campos
    list_filter = ("fecha_creacion", "fecha_modificacion")
    
    # Orden por defecto de los post
    ordering = ("autor", "titulo", "fecha_creacion")
    
    # Determino los campos de solo lectura
    readonly_fields = ("fecha_creacion", "codigo")
