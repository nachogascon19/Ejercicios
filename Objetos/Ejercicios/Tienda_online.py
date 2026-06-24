
class Producto:
    def __init__ (self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

class Tienda:
    def __init__ (self):
        self.productos = []

    def agregar_productos (self, producto):
        self.productos.append(producto)

    def mostrar_productos (self):
        for producto in self.productos:
            print(f"Producto: {producto.nombre}, Precio: {producto.precio} EU, Stock: {producto.stock}")

    def comprar_producto (self, nombre, cantidad):
        for producto in self.productos:
            if producto.nombre == nombre:
                if producto.stock >= cantidad:
                    producto.stock -= cantidad
                    print(f"Compra exitosa. Total: {producto.precio * cantidad} EU")
                else:
                    print("No hay suficiente stock.")

                return
            
        print("Producto no encontrado.")


tienda = Tienda()
producto1 = Producto("Camiseta", 20, 50)
producto2 = Producto("Pantalon", 30, 30)

tienda.agregar_productos(producto1)
tienda.agregar_productos(producto2)
tienda.mostrar_productos()

tienda.comprar_producto("Zapatos", 55)
tienda.mostrar_productos()