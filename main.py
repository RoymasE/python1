import Atencion as at 
class main:
    def __init__(self):
        pass


    def escogerOpciones(self):

       print("=============Menu==============")
       print("0) Salir") 
       print("")
       print("1) Pedir atencion")
       print("")
       print("2) Detalle de venta previa")
       print("")
       print("3) Lista de objetivo")
       print("")
       print("==============================")



    
    def escoger(self, opcion):
        atencion = at()
        match opcion:
            case 0:
              print(f"\nSaliendo......")
            case 1:
              atencion.atenderVenta()
            case 2:
               atencion.verInventario()
            case 3:
               atencion.verCompra()
            case _:
               print("Error")
menu = main()
menu.escogerOpcion()

