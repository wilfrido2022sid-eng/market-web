from django.shortcuts import render, redirect, get_object_or_404
from django.db import connection
from django.core.paginator import Paginator
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from .models import Proveedor, Categorias, Producto


#region clientes
def home(request):
    return render(request, 'home.html')

def registrar_cliente(request):
    if request.method == 'POST':
        nom = request.POST.get('nombre')
        ape = request.POST.get('apellido')
        cel = request.POST.get('celular')
        dir_cli = request.POST.get('direccion')
        tip = request.POST.get('tipoIdentificacion')
        num = request.POST.get('identificacion')
        cor = request.POST.get('correo')
        if all([nom, ape, cel, dir_cli, tip, num, cor]):
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL sp_insertarcliente(%s, %s, %s, %s, %s, %s, %s)",
                    [num, tip, nom, ape, dir_cli, cel, cor]
                )
            messages.success(request, "Cliente registrado correctamente.")
            return redirect('listarcliente')
    return render(request, 'cliente/registrarcliente.html')

def listar_cliente(request):
    busqueda = request.GET.get('q', '').strip()
    with connection.cursor() as cursor:
        if busqueda:
            cursor.execute("CALL sp_buscarcliente(%s)", [busqueda])
        else:
            cursor.execute("CALL sp_listarcliente()")
        clientes = cursor.fetchall()
    paginator = Paginator(clientes, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'cliente/listarcliente.html', {
        'page_obj': page_obj,
        'busqueda': busqueda
    })

def eliminar_cliente(request, cliente_id):
    if request.method == 'POST':
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM clientes WHERE id = %s", [cliente_id])
        messages.success(request, "El cliente ha sido eliminado permanentemente.")
    return redirect('listarcliente')

def actualizar_cliente(request, cliente_id):
    if request.method == 'POST':
        nom = request.POST.get('nombre')
        ape = request.POST.get('apellido')
        tel = request.POST.get('celular')
        dir_cli = request.POST.get('direccion')
        tip = request.POST.get('tipoIdentificacion')
        ide = request.POST.get('identificacion')
        correo = request.POST.get('correo')
        estado = request.POST.get('estado')
        with connection.cursor() as cursor:
            cursor.execute(
                "CALL sp_actualizarcliente(%s, %s, %s, %s, %s, %s, %s, %s, %s)",
                [cliente_id, tip, nom, ape, dir_cli, tel, correo, ide, estado]
            )
        messages.success(request, "Cliente actualizado correctamente.")
        return redirect('listarcliente')
    with connection.cursor() as cursor:
        cursor.execute("CALL sp_consultarcliente(%s)", [cliente_id])
        cliente = cursor.fetchone()
    if not cliente:
        messages.error(request, "El cliente no existe.")
        return redirect('listarcliente')
    return render(request, 'cliente/actualizarcliente.html', {'cliente': cliente})
#endregion

#region proveedor
def registrar_proveedor(request):
    if request.method == 'POST':
        ide = request.POST.get('identificacion')
        tip = request.POST.get('tipoIdentificacion')
        nom = request.POST.get('nombre')
        tel = request.POST.get('telefono')
        dir_prov = request.POST.get('direccion')
        cor = request.POST.get('correo')
        if all([ide, tip, nom, tel, dir_prov, cor]):
            Proveedor.objects.create(
                identificacion=ide,
                tipo=tip,
                nombre=nom,
                telefono=tel,
                direccion=dir_prov,
                email=cor
            )
            messages.success(request, "Proveedor registrado correctamente.")
            return redirect('listarproveedor')
    return render(request, 'proveedor/registrarproveedor.html')

def listar_proveedor(request):
    busqueda = request.GET.get('q', '').strip()
    if busqueda:
        proveedores = Proveedor.objects.filter(nombre__icontains=busqueda).order_by('nombre')
    else:
        proveedores = Proveedor.objects.all().order_by('id')
    paginator = Paginator(proveedores, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'proveedor/listarproveedor.html', {
        'page_obj': page_obj,
        'busqueda': busqueda
    })

def actualizar_proveedor(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    if request.method == 'POST':
        proveedor.tipo = request.POST.get('tipoIdentificacion')
        proveedor.identificacion = request.POST.get('identificacion')
        proveedor.nombre = request.POST.get('nombre')
        proveedor.direccion = request.POST.get('direccion')
        proveedor.telefono = request.POST.get('telefono')
        proveedor.email = request.POST.get('email')
        proveedor.estado = request.POST.get('estado') == '1'
        proveedor.save()
        messages.success(request, "Proveedor actualizado correctamente.")
        return redirect('listarproveedor')
    return render(request, 'proveedor/actualizarproveedor.html', {'proveedor': proveedor})

def eliminar_proveedor(request, proveedor_id):
    if request.method == 'POST':
        Proveedor.objects.filter(id=proveedor_id).delete()
        messages.success(request, "Proveedor eliminado correctamente.")
    return redirect('listarproveedor')
#endregion

#region categoria
def registrar_categoria(request):
    if request.method == 'POST':
        nom = request.POST.get('nombre')
        descp = request.POST.get('descripcion')
        est = request.POST.get('estado')
        if nom and descp:
            Categorias.objects.create(
                nombre=nom,
                descripcion=descp,
                estado=(est == '1')
            )
            messages.success(request, "Categoría registrada correctamente.")
            return redirect('listarcategoria')
    return render(request, 'categoria/registrarcategoria.html')

def listar_categoria(request):
    busqueda = request.GET.get('q', '').strip()
    categorias = Categorias.objects.filter(estado=True)
    if busqueda:
        categorias = categorias.filter(nombre__icontains=busqueda)
    paginator = Paginator(categorias, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'categoria/listarcategoria.html', {
        'page_obj': page_obj,
        'busqueda': busqueda
    })

def actualizar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categorias, id=categoria_id)
    if request.method == 'POST':
        categoria.nombre = request.POST.get('nombre')
        categoria.descripcion = request.POST.get('descripcion')
        categoria.estado = request.POST.get('estado') == '1'
        categoria.save()
        messages.success(request, "Categoría actualizada correctamente.")
        return redirect('listarcategoria')
    return render(request, 'categoria/actualizarcategoria.html', {'categoria': categoria})

def eliminar_categoria(request, categoria_id):
    if request.method == 'POST':
        Producto.objects.filter(categoria_id=categoria_id).update(estado=False)
        Categorias.objects.filter(id=categoria_id).update(estado=False)
        messages.success(request, "Categoría y sus productos fueron desactivados correctamente.")
    return redirect('listarcategoria')
#endregion

#region producto
def registrar_producto(request):
    if request.method == 'POST':
        cod = request.POST.get('codigo')
        nom = request.POST.get('nombre')
        cos = request.POST.get('costo')
        pre = request.POST.get('precio')
        iva = request.POST.get('iva')
        stock = request.POST.get('stock', 0)
        minstock = request.POST.get('minstock')
        categoria_id = request.POST.get('categoria')
        if all([cod, nom, cos, pre, minstock, categoria_id]):
            nombre_imagen = None
            if 'imagen' in request.FILES:
                imagen = request.FILES['imagen']
                fs = FileSystemStorage()
                nombre_imagen = fs.save(imagen.name, imagen)
            Producto.objects.create(
                codigo=cod,
                nombre=nom,
                costo=cos,
                precio=pre,
                iva=iva if iva else None,
                stock=stock,
                minstock=minstock,
                categoria_id=categoria_id,
                imagen=nombre_imagen
            )
            messages.success(request, "Producto registrado correctamente.")
            return redirect('listarproducto')
    categorias = Categorias.objects.filter(estado=True)
    return render(request, 'producto/registrarproducto.html', {'categorias': categorias})

def listar_producto(request):
    busqueda = request.GET.get('q', '').strip()
    productos = Producto.objects.all().order_by('id')
    if busqueda:
        productos = productos.filter(nombre__icontains=busqueda)
    paginator = Paginator(productos, 8)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'producto/listarproducto.html', {
        'page_obj': page_obj,
        'busqueda': busqueda
    })

def actualizar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.codigo = request.POST.get('codigo')
        producto.nombre = request.POST.get('nombre')
        producto.costo = request.POST.get('costo')
        producto.precio = request.POST.get('precio')
        producto.iva = request.POST.get('iva') or None
        producto.stock = request.POST.get('stock', 0)
        producto.minstock = request.POST.get('minstock')
        producto.estado = request.POST.get('estado') == '1'
        producto.categoria_id = request.POST.get('categoria')
        if 'imagen' in request.FILES:
            imagen = request.FILES['imagen']
            fs = FileSystemStorage()
            producto.imagen = fs.save(imagen.name, imagen)
        producto.save()
        messages.success(request, "Producto actualizado correctamente.")
        return redirect('listarproducto')
    categorias = Categorias.objects.filter(estado=True)
    return render(request, 'producto/actualizarproducto.html', {
        'producto': producto,
        'categorias': categorias
    })

def eliminar_producto(request, producto_id):
    if request.method == 'POST':
        Producto.objects.filter(id=producto_id).delete()
        messages.success(request, "Producto eliminado correctamente.")
    return redirect('listarproducto')
#endregion


#region ProCliente
# region ProCliente
from decimal import Decimal
from .models import Proveedor, Categorias, Producto, Factura, DetalleFactura, PagosFactura, FormaPago

def home_cliente(request):
    categorias = Categorias.objects.filter(estado=True)
    productos = Producto.objects.filter(estado=True).select_related('categoria').order_by('-id')[:4]
    for producto in productos:
        producto.precio_formateado = "{:,.0f}".format(producto.precio).replace(',', '.')
    return render(request, 'pclientes/home.html', {
        'categorias': categorias,
        'productos': productos
    })

def catalogo_cliente(request):
    categorias = Categorias.objects.filter(estado=True)
    categoria_id = request.GET.get('categoria')
    busqueda = request.GET.get('q', '').strip()
    orden = request.GET.get('orden', 'az')
    productos = Producto.objects.filter(estado=True)

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    if busqueda:
        productos = productos.filter(nombre__icontains=busqueda)

    if orden == 'az':
        productos = productos.order_by('nombre')
    elif orden == 'za':
        productos = productos.order_by('-nombre')
    elif orden == 'precio_asc':
        productos = productos.order_by('precio')
    elif orden == 'precio_desc':
        productos = productos.order_by('-precio')
    elif orden == 'mas_vendidos':
        productos = productos.order_by('-stock')

    for prod in productos:
        prod.precio_formateado = "{:,.0f}".format(prod.precio).replace(',', '.')

    return render(request, 'pclientes/catalogo.html', {
        'productos': productos,
        'categorias': categorias,
        'categoria_id': categoria_id,
        'orden': orden,
        'busqueda': busqueda,
    })

def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    carrito = request.session.get('carrito', {})
    prod_id = str(producto_id)
    cantidad = int(request.POST.get('cantidad', 1))

    # Validar stock disponible antes de agregar
    cantidad_actual = carrito.get(prod_id, {}).get('cantidad', 0)
    if (cantidad_actual + cantidad) > producto.stock:
        messages.error(request, f"No hay suficiente stock disponible para {producto.nombre}. Stock actual: {producto.stock}")
        return redirect('catalogo_cliente')

    if prod_id in carrito:
        carrito[prod_id]['cantidad'] += cantidad
    else:
        carrito[prod_id] = {
            'id': producto.id,
            'nombre': producto.nombre,
            'precio': float(producto.precio),
            'cantidad': cantidad,
            'imagen': str(producto.imagen) if producto.imagen else ''
        }

    request.session['carrito'] = carrito
    messages.success(request, f"¡{producto.nombre} fue añadido al carrito!")
    return redirect('catalogo_cliente')

def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    total = 0

    for key, item in carrito.items():
        subtotal = item['precio'] * item['cantidad']
        total += subtotal
        item['subtotal'] = subtotal
        item['precio_formateado'] = "{:,.0f}".format(item['precio']).replace(',', '.')
        item['subtotal_formateado'] = "{:,.0f}".format(subtotal).replace(',', '.')

    total_formateado = "{:,.0f}".format(total).replace(',', '.')

    return render(request, 'pclientes/carrito.html', {
        'carrito': carrito,
        'total': total_formateado
    })

def actualizar_carrito(request, producto_id):
    if request.method == 'POST':
        carrito = request.session.get('carrito', {})
        prod_id = str(producto_id)
        nueva_cantidad = int(request.POST.get('cantidad', 1))
        
        if prod_id in carrito:
            producto = get_object_or_404(Producto, id=producto_id)
            if nueva_cantidad > producto.stock:
                messages.error(request, f"Solo hay {producto.stock} unidades disponibles de {producto.nombre}.")
                return redirect('ver_carrito')
            
            if nueva_cantidad > 0:
                carrito[prod_id]['cantidad'] = nueva_cantidad
            else:
                del carrito[prod_id]
                
        request.session['carrito'] = carrito
        messages.success(request, "Carrito actualizado correctamente.")
    return redirect('ver_carrito')

def vaciar_carrito(request):
    request.session['carrito'] = {}
    messages.info(request, "Carrito vaciado correctamente.")
    return redirect('ver_carrito')

def checkout(request):
    carrito = request.session.get('carrito', {})
    if not carrito:
        messages.error(request, "El carrito está vacío.")
        return redirect('catalogo_cliente')
        
    total = 0
    for item in carrito.values():
        subtotal = item['precio'] * item['cantidad']
        item['subtotal_formateado'] = "{:,.0f}".format(subtotal).replace(',', '.')
        item['precio_formateado'] = "{:,.0f}".format(item['precio']).replace(',', '.')
        total += subtotal

    total_formateado = "{:,.0f}".format(total).replace(',', '.')
    formas_pago = FormaPago.objects.all()

    return render(request, 'pclientes/checkout.html', {
        'carrito': carrito,
        'total': total_formateado,
        'formas_pago': formas_pago
    })

def procesar_pedido(request):
    if request.method == 'POST':
        carrito = request.session.get('carrito', {})
        if not carrito:
            messages.error(request, "El carrito está vacío.")
            return redirect('catalogo_cliente')

        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        identificacion = request.POST.get('identificacion')
        celular = request.POST.get('celular')
        direccion = request.POST.get('direccion')
        forma_pago_id = request.POST.get('forma_pago')

        if not all([nombre, apellido, identificacion, celular, direccion, forma_pago_id]):
            messages.error(request, "Por favor completa todos los campos obligatorios del formulario.")
            return redirect('checkout')

        # ----------------------------------------------------
        # 0. BUSCAR O REGISTRAR CLIENTE AUTOMÁTICAMENTE
        # ----------------------------------------------------
        cliente_id = None
        with connection.cursor() as cursor:
            # Consultar si el cliente ya existe por número de identificación
            cursor.execute("SELECT id FROM clientes WHERE identificacion = %s", [identificacion])
            row = cursor.fetchone()

            if row:
                cliente_id = row[0]
            else:
                # Separar nombre y apellido para el procedimiento almacenado
                partes_nombre = nombre.strip().split(' ', 1)
                nom_cli = partes_nombre[0]
                ape_cli = partes_nombre[1] if len(partes_nombre) > 1 else ''

                # Insertar cliente usando tu Stored Procedure existente
                cursor.execute(
                    "CALL sp_insertarcliente(%s, %s, %s, %s, %s, %s, %s)",
                    [identificacion, 'CC', nom_cli, ape_cli, direccion, celular, '']
                )

                # Obtener el ID asignado al nuevo cliente
                cursor.execute("SELECT id FROM clientes WHERE identificacion = %s", [identificacion])
                nuevo_row = cursor.fetchone()
                if nuevo_row:
                    cliente_id = nuevo_row[0]

        # ----------------------------------------------------
        # 1. CREAR FACTURA VINCULADA AL CLIENTE
        # ----------------------------------------------------
        total_compra = Decimal('0.00')
        for item in carrito.values():
            total_compra += Decimal(str(item['precio'])) * item['cantidad']

        factura = Factura.objects.create(
            idcliente=cliente_id,  # Vincula el ID del cliente encontrado o creado
            subtotal=total_compra,
            descuento=Decimal('0.00'),
            iva=Decimal('0.00'),
            total=total_compra,
            estado='PAGADA'
        )

        # ----------------------------------------------------
        # 2. REGISTRAR FORMA DE PAGO CON EL ORM
        # ----------------------------------------------------
        forma_pago_obj = get_object_or_404(FormaPago, id=forma_pago_id)
        PagosFactura.objects.create(
            factura=factura,
            forma_pago=forma_pago_obj,
            valor=total_compra
        )

        # ----------------------------------------------------
        # 3. REGISTRAR DETALLES Y DESCONTAR STOCK
        # ----------------------------------------------------
        for prod_id, item in carrito.items():
            try:
                producto = Producto.objects.get(id=prod_id)
                precio_u = Decimal(str(item['precio']))
                cant = item['cantidad']
                subtot = precio_u * cant

                DetalleFactura.objects.create(
                    factura=factura,
                    producto=producto,
                    cantidad=cant,
                    precio=precio_u,
                    iva=Decimal('0.00'),
                    valortotal=subtot
                )

                if producto.stock >= cant:
                    producto.stock -= cant
                    producto.save()

            except Producto.DoesNotExist:
                continue

        # ----------------------------------------------------
        # 4. PREPARAR RESUMEN Y LIMPIAR CARRITO
        # ----------------------------------------------------
        for item in carrito.values():
            sub = Decimal(str(item['precio'])) * item['cantidad']
            item['precio_formateado'] = "{:,.0f}".format(item['precio']).replace(',', '.')
            item['subtotal_formateado'] = "{:,.0f}".format(sub).replace(',', '.')

        request.session['resumen_compra'] = {
            'factura_id': factura.id,
            'nombre': nombre,
            'apellido': apellido,
            'identificacion': identificacion,
            'celular': celular,
            'direccion': direccion,
            'forma_pago': forma_pago_obj.nombre,
            'total': "{:,.0f}".format(total_compra).replace(',', '.'),
            'carrito': carrito
        }
        request.session['carrito'] = {}
        messages.success(request, "¡Tu pedido ha sido procesado con éxito!")
        return redirect('pedido_confirmado')
    return redirect('checkout') 

def confirmacion(request):
    resumen = request.session.get('resumen_compra', None)
    return render(request, 'pclientes/confirmacion.html', {'resumen': resumen})

# endregion

#endregion
