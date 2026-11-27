from django.db import models

class Proveedor(models.Model):
    identificacion = models.CharField(max_length=10)
    tipo = models.CharField(max_length=45)
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=150)
    telefono = models.CharField(max_length=10)
    email = models.CharField(max_length=45)
    estado = models.BooleanField(default=True)

    class Meta:
        db_table = 'proveedores'


class Categorias(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    estado = models.BooleanField(default=True)

    class Meta:
        db_table = 'categorias'


class Producto(models.Model):
    codigo = models.CharField(max_length=45, unique=True)
    nombre = models.CharField(max_length=100)
    costo = models.DecimalField(max_digits=12, decimal_places=2)
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    iva = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    stock = models.IntegerField(default=0)
    minstock = models.IntegerField()
    imagen = models.CharField(max_length=255, null=True, blank=True)
    estado = models.BooleanField(default=True)

    categoria = models.ForeignKey(
        Categorias, 
        on_delete=models.PROTECT, 
        db_column='idCategorias'
    )

    class Meta:
        db_table = 'productos'

class FormaPago(models.Model):
    nombre = models.CharField(max_length=50)

    class Meta:
        db_table = 'formapago'


class Factura(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    idcliente = models.IntegerField(db_column='idcliente', null=True, blank=True)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    descuento = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    iva = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(max_length=20, default='PAGADA')
    idempleado = models.IntegerField(db_column='idempleado', null=True, blank=True)

    class Meta:
        db_table = 'facturas'


class DetalleFactura(models.Model):
    factura = models.ForeignKey(Factura, on_delete=models.CASCADE, db_column='idfactura')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, db_column='idproducto')
    cantidad = models.IntegerField()
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    iva = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    valortotal = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'detallefactura'


class PagosFactura(models.Model):
    factura = models.ForeignKey(Factura, on_delete=models.CASCADE, db_column='idfactura')
    forma_pago = models.ForeignKey(FormaPago, on_delete=models.PROTECT, db_column='idforma')
    valor = models.DecimalField(max_digits=12, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pagosfactura'