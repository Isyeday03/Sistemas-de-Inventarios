from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        # Evita duplicados por ID
        if any(p.id == producto.id for p in self.productos):
            return False
        self.productos.append(producto)
        return True

    def modificar_producto(self, producto):
        for i, p in enumerate(self.productos):
            if p.id == producto.id:
                self.productos[i] = producto
                return True
        return False

    def eliminar_producto(self, id_producto):
        for i, p in enumerate(self.productos):
            if p.id == id_producto:
                del self.productos[i]
                return True
        return False

    def mostrar_productos(self):
        return self.productos

    def cargar_inventario(self, archivo):
        self.productos = []
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    datos = linea.strip().split(",")
                    if len(datos) == 4:
                        prod = Producto(datos[0], datos[1], int(datos[2]), float(datos[3]))
                        self.productos.append(prod)
        except FileNotFoundError:
            pass

    def guardar_inventario(self, archivo):
        # Crea la carpeta si no existe
        import os
        carpeta = os.path.dirname(archivo)
        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta)
        with open(archivo, "w", encoding="utf-8") as f:
            for p in self.productos:
                f.write(f"{p.id},{p.nombre},{p.cantidad},{p.precio}\n")