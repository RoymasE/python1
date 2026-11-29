import  Reguistro as rg 
class Atencion:
      reguistro = rg()
	
      def verInventario():
        print("")
		
       @classmethod 
      def atenderVenta(cls):   
          cls.reguistro.iniciarCompra()
    

    
    

      @classmethod
      def verCompra(cls):
          print("")
