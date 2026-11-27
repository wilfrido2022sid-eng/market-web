from django.contrib import admin
from django.urls import path
from marketweb import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # PORTAL PÚBLICO
    path('', views.home_cliente, name='home_cliente'),
    path('catalogo/', views.catalogo_cliente, name='catalogo_cliente'),
    
    # CARRITO Y CHECKOUT
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('carrito/agregar/<int:producto_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/actualizar/<int:producto_id>/', views.actualizar_carrito, name='actualizar_carrito'),
    path('carrito/vaciar/', views.vaciar_carrito, name='vaciar_carrito'),
    path('cliente/checkout/', views.checkout, name='checkout'),
    path('cliente/procesar_pedido/', views.procesar_pedido, name='procesar_pedido'),
    path('cliente/confirmacion/', views.confirmacion, name='pedido_confirmado'),

    # DASHBOARD ADMIN
    path('adminis/', views.home, name='home'),

    # MÓDULOS DEL ADMINISTRADOR
    path('registrarcliente/', views.registrar_cliente, name='registrarcliente'),
    path('listarcliente/', views.listar_cliente, name='listarcliente'),
    path('eliminarcliente/<str:cliente_id>/', views.eliminar_cliente, name='eliminarcliente'),
    path('actualizarcliente/<str:cliente_id>/', views.actualizar_cliente, name='actualizarcliente'),

    path('proveedores/registrar/', views.registrar_proveedor, name='registrarproveedor'),
    path('proveedores/listar/', views.listar_proveedor, name='listarproveedor'),
    path('proveedores/actualizar/<int:proveedor_id>/', views.actualizar_proveedor, name='actualizarproveedor'),
    path('proveedores/eliminar/<int:proveedor_id>/', views.eliminar_proveedor, name='eliminarproveedor'),

    path('categorias/registrar/', views.registrar_categoria, name='registrarcategoria'),
    path('categorias/listar/', views.listar_categoria, name='listarcategoria'),
    path('categorias/actualizar/<int:categoria_id>/', views.actualizar_categoria, name='actualizarcategoria'),
    path('categorias/eliminar/<int:categoria_id>/', views.eliminar_categoria, name='eliminarcategoria'),
    
    path('producto/registrar/', views.registrar_producto, name='registrarproducto'),
    path('producto/listar/', views.listar_producto, name='listarproducto'),
    path('producto/actualizar/<int:producto_id>/', views.actualizar_producto, name='actualizarproducto'),
    path('producto/eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminarproducto'),
]