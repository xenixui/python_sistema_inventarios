class Producto:
    """
    Clase para definir el producto.
    
    Los atributos necesario son nombre del producto, precio y cantidad.
    
    Incluye validaciones para que el precio no sea negativo, 
    el nombre no esté vacío y la cantidad sea mayor o igual a cero.
    """
    def __init__(self, nombre: str, precio: float, cantidad: int):
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")        
        self.nombre = nombre

        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.precio = round(precio,2)

        if cantidad < 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        self.cantidad = cantidad
            
        print("Producto creado correctamente")

    def actualizar_precio(self, nuevo_precio):
        """Actualiza el precio del producto. Debe ser un número positivo"""
        try:
            if nuevo_precio < 0:
                raise ValueError("El nuevo precio no puede ser negativo")
            self.precio = round(nuevo_precio,2)
            print(f"Precio actualizado a: {self.precio}")
        except ValueError as e:
            print(f"Error al actualizar precio: {e}")
        return self.precio

    def actualizar_cantidad(self, nueva_cantidad):
        """Actualiza la cantidad del producto. Debe ser un número positivo"""
        try:
            if nueva_cantidad < 0:
                raise ValueError("La nueva cantidad no puede ser negativa")
            self.cantidad = nueva_cantidad
            print(f"Cantidad actualizada a: {self.cantidad}")
        except ValueError as e:
            print(f"Error al actualizar cantidad: {e}")
        return self.cantidad

    def calcular_valor_total(self)-> float:
        """Calcula valor total del producto, multiplicando precio por cantidad"""
        valor_total = round(self.precio * self.cantidad, 2)
        return valor_total

    def __str__(self):
        return f"Producto: {self.nombre}, precio: {self.precio}, cantidad: {self.cantidad}"
    
class Inventario():
    def __init__(self):
        self.inventario = []

    def agregar_producto(self, producto):
        self.inventario.append(producto)
        return self.inventario

    def buscar_producto(self, nombre:str):
        try:
            for producto in self.inventario:
                if nombre.lower() == producto.nombre.lower():
                    return producto
            raise ValueError(f"Producto {nombre} no encontrado")
        except ValueError as e:
            print(e)
            return None

    def calcular_valor_inventario(self):
        valor_total_inventario = 0
        for producto in self.inventario:
            valor_total_inventario += producto.precio * producto.cantidad
        return valor_total_inventario

    def listar_productos(self):
        print("Productos:")
        for producto in self.inventario:
            if isinstance(producto, Producto):
                print(f"Producto: {producto.nombre} con precio: {producto.precio} y cantidad: {producto.cantidad}")
    
def menu_principal():
    producto = None
    mensaje = "Seleccione una opción:"
    m1 = "➕Agregar producto - 1"
    m2 = "💵Actualizar precio - 2"
    m3 = "🔁Actualizar cantidad - 3"
    m4 = "💲Calcular valor total - 4"
    m5 = "➕Agregar producto al inventario - 5"
    m6 = "🔎Buscar producto - 6"
    m7 = "💲Calcular valor total inventario - 7"
    m8 = "🧾Lista de productos - 8"
    m9 = "🚪Salir - 9"
    
    while True:
            print("Gestión de productos:\n")
            print(f"{m1}\n{m2}\n{m3}\n{m4}\n")
            print("Gestión de inventario:\n")
            print(f"{m5}\n{m6}\n{m7}\n{m8}\n")
            print(f"{m9}")
        
            seleccion = input(mensaje)
        
            if seleccion.lower() in ["1", "uno", "one"]:
                try:
                    nombre = input("Nombre producto: ")
                    precio = float(input("Precio producto: "))
                    cantidad = int(input("Cantidad: "))
                    producto = Producto(nombre, precio, cantidad)
                except ValueError as e:
                    print("Error al crear producto:", e)
        
            elif seleccion.lower() in ["2", "dos", "two"]:
                if producto:
                    nuevo_precio = float(input("Nuevo precio: "))
                    producto.actualizar_precio(nuevo_precio)
                else:
                    print("Primero tiene que agregar un producto")
                    
            elif seleccion.lower() in ["3", "tres", "three"]:
                if producto:
                    nueva_cantidad = int(input("Nueva cantidad:"))
                    producto.actualizar_cantidad(nueva_cantidad)
                else:
                    print("Primero tiene que agregar un producto")
        
            elif seleccion.lower() in ["4", "cuatro", "four"]:
                if producto:
                    print(f"Valor total del producto: {producto.calcular_valor_total()}")
                else:
                    print("Primero tiene que agregar un producto")
                    
            elif seleccion.lower() in ["5", "cinco", "five"]:
                if producto:
                    inventario.agregar_producto(producto)
                else:
                    print("Primero tiene que agregar un producto")
        
            elif seleccion.lower() in ["6", "seis", "six"]:
                buscador = input("Introduzca un producto a buscar: ")
                producto_encontrado = inventario.buscar_producto(buscador)
                if producto_encontrado:
                    print(f"Resultados de búsqueda: {producto_encontrado}")
                else:
                    print("Resultados de búsqueda: sin resultados")
                
            elif seleccion.lower() in ["7", "siete", "seven"]:
                print(f"Valor total del inventario: {inventario.calcular_valor_inventario()}")
        
            elif seleccion.lower() in ["8", "ocho", "eight"]:
                print("Listado de productos en inventario:")
                inventario.listar_productos()

            elif seleccion.lower() in ["9", "nueve", "nine"]:
                print("Ha salido del programa")
                break

            else:
                print("Por favor, introduzca una opción de 1 a 9")
        
if __name__ == "__main__":
    inventario = Inventario()
    menu_principal()   
    
