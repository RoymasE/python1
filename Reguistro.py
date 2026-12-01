class Reguistro:

	nombreproducto = "No realizo una venta "
	precioproducto = 0.0
	unidadescompradas = 0
	nombredelcliente = "No realizo una venta "
	nombrevendedor = "No realizo una venta " 
	fecha = "No realizo una venta "

	@classmethod
	def iniciarCompra(cls):
		print("+++++++++++++++++++++++++++++")
		nombrep = input("Ingrese el nombre del producto: ")
		cls.nombreproducto = nombrep
		preciop = input("Ingrese el precio del producto: ")
		cls.precioproducto = float(preciop)
		unidad = input("Ingrese las unidades del producto: ")
		cls.unidadescompradas = int(unidad)
		nombrec = input("Ingrese el nombre del cliente: ")
		cls.nombredelcliente = nombrec
		nombrev = input("Ingrese el nombre del vendedor: ")
		cls.nombrevendedor = nombrev
		fechaf = input("Ingrese la fecha (dd/mm/yy): ")
		cls.fecha = fechaf 
		print("+++++++++++++++++++++++++++++")
