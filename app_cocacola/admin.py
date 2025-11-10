from django.contrib import admin
from .models import Cliente, Proveedor, Producto

# ==========================================
# ADMIN: CLIENTE
# ==========================================
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'telefono', 'email', 'fecha_registro')
    search_fields = ('nombre', 'apellido', 'email', 'telefono')

# ==========================================
# ADMIN: PROVEEDOR
# ==========================================
@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_empresa', 'contacto', 'telefono', 'correo', 'pais')
    search_fields = ('nombre_empresa', 'contacto', 'correo', 'telefono')

# ==========================================
# ADMIN: PRODUCTO
# ==========================================
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre_producto',
        'categoria',
        'precio_unitario',
        'stock_actual',
        'fecha_fabricacion',
        'fecha_vencimiento',
        'cliente',
        'proveedor'
    )
    search_fields = ('nombre_producto', 'categoria')
    list_filter = ('categoria', 'proveedor', 'cliente')
