from Reguistro import  Reguistro as rg 
class Atencion:
	reguistro = rg()
	def verInventario(self):
		lista = []
		lista.append("Arroz-12")
		lista.append("Abena-3")
		lista.append("Azucar-5")
		lista.append("Jarabe-9")
		print("==================")
		print("/Nombre-Precio")
		for i in lista:
			print(i)
		print("==================")
	@classmethod 
	def atenderVenta(cls):   
		cls.reguistro.iniciarCompra()

	@classmethod
	def verCompra(cls):
		print(f"========Venta realizada=============")
		print(f"\n")
		print(f"Nombre del cliente: {cls.reguistro.nombredelcliente}")
		print(f"\n")
		print(f"Nombre del vendedor: {cls.reguistro.nombrevendedor}")
		print(f"\n")
		print(f"Nombre del producto: {cls.reguistro.nombreproducto}")
		print(f"\n")
		print(f"Unidad de productos comprados: {cls.reguistro.unidadescompradas}")
		print(f"\n")
		print(f"Precio de productos comprados: {cls.reguistro.precioproducto}")
		print(f"\n")
		unidad = cls.reguistro.unidadescompradas
		precio = cls.reguistro.precioproducto
		print(f"Precio total: {unidad* precio}")
		print(f"\n")
		print(f"Fecha: {cls.reguistro.fecha}")
		print(f"\n")
		print(f"==========================")
		
		
