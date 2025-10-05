import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tkinter import Tk, Label, Button, messagebox, Toplevel, Entry, StringVar, IntVar, simpledialog, Frame
from producto import Producto
from inventario import Inventario

class Interfaz:
    def __init__(self, master):
        self.master = master
        master.title("Gestión de Inventario")
        master.configure(bg="#f0f4f7")

        self.label = Label(master, text="Sistema de Gestión de Inventario", font=("Arial", 18, "bold"), bg="#f0f4f7", fg="#2c3e50", pady=20)
        self.label.pack()

        info = Label(master, text="Estudiante: Edwin Armijos\nCarrera: Ingeniería en Tecnologías de la Información\nParalelo: A", font=("Times", 12), bg="#f0f4f7", fg="#34495e")
        info.pack(pady=(0, 20))

        boton_frame = Frame(master, bg="#f0f4f7")
        boton_frame.pack(pady=10)

        self.boton_agregar = Button(boton_frame, text="Agregar Producto", command=self.agregar_producto, width=20, bg="#27ae60", fg="white", font=("Arial", 11, "bold"))
        self.boton_agregar.grid(row=0, column=0, padx=10, pady=5)

        self.boton_modificar = Button(boton_frame, text="Modificar Producto", command=self.modificar_producto, width=20, bg="#2980b9", fg="white", font=("Arial", 11, "bold"))
        self.boton_modificar.grid(row=1, column=0, padx=10, pady=5)

        self.boton_eliminar = Button(boton_frame, text="Eliminar Producto", command=self.eliminar_producto, width=20, bg="#c0392b", fg="white", font=("Arial", 11, "bold"))
        self.boton_eliminar.grid(row=2, column=0, padx=10, pady=5)

        self.boton_mostrar = Button(boton_frame, text="Mostrar Productos", command=self.mostrar_productos, width=20, bg="#f39c12", fg="white", font=("Arial", 11, "bold"))
        self.boton_mostrar.grid(row=3, column=0, padx=10, pady=5)

        self.inventario = Inventario()
        self.archivo = "../data/inventario.txt"
        self.inventario.cargar_inventario(self.archivo)

    def agregar_producto(self):
        self.ventana_producto("Agregar Producto", self.inventario.agregar_producto, guardar=True)

    def modificar_producto(self):
        self.ventana_producto("Modificar Producto", self.inventario.modificar_producto, guardar=True)

    def eliminar_producto(self):
        id_producto = self.pedir_id("Eliminar Producto")
        if id_producto:
            if self.inventario.eliminar_producto(id_producto):
                self.inventario.guardar_inventario(self.archivo)
                messagebox.showinfo("Éxito", "Producto eliminado.")
            else:
                messagebox.showerror("Error", "No se encontró el producto.")

    def mostrar_productos(self):
        productos = self.inventario.mostrar_productos()
        if productos:
            texto = ""
            for p in productos:
                texto += f"ID: {p.id} | Nombre: {p.nombre} | Cantidad: {p.cantidad} | Precio: {p.precio}\n"
            messagebox.showinfo("Productos en Inventario", texto)
        else:
            messagebox.showinfo("Productos en Inventario", "No hay productos registrados.")

    def ventana_producto(self, titulo, accion, guardar=False):
        ventana = Toplevel(self.master)
        ventana.title(titulo)
        ventana.configure(bg="#eaf2f8")

        Label(ventana, text="ID:", font=("Arial", 10, "bold"), bg="#eaf2f8").grid(row=0, column=0, padx=10, pady=5)
        id_var = StringVar()
        Entry(ventana, textvariable=id_var, font=("Arial", 10)).grid(row=0, column=1, padx=10, pady=5)

        Label(ventana, text="Nombre:", font=("Arial", 10, "bold"), bg="#eaf2f8").grid(row=1, column=0, padx=10, pady=5)
        nombre_var = StringVar()
        Entry(ventana, textvariable=nombre_var, font=("Arial", 10)).grid(row=1, column=1, padx=10, pady=5)

        Label(ventana, text="Cantidad:", font=("Arial", 10, "bold"), bg="#eaf2f8").grid(row=2, column=0, padx=10, pady=5)
        cantidad_var = IntVar()
        Entry(ventana, textvariable=cantidad_var, font=("Arial", 10)).grid(row=2, column=1, padx=10, pady=5)

        Label(ventana, text="Precio:", font=("Arial", 10, "bold"), bg="#eaf2f8").grid(row=3, column=0, padx=10, pady=5)
        precio_var = StringVar()
        Entry(ventana, textvariable=precio_var, font=("Arial", 10)).grid(row=3, column=1, padx=10, pady=5)

        Button(ventana, text="Guardar", command=lambda: self.guardar_producto(accion, id_var.get(), nombre_var.get(), cantidad_var.get(), precio_var.get(), ventana, guardar),
               bg="#16a085", fg="white", font=("Arial", 10, "bold"), width=15).grid(row=4, columnspan=2, pady=15)

    def guardar_producto(self, accion, id, nombre, cantidad, precio, ventana, guardar):
        try:
            cantidad = int(cantidad)
            precio = float(precio)
            producto = Producto(id, nombre, cantidad, precio)
            resultado = accion(producto)
            if resultado:
                if guardar:
                    self.inventario.guardar_inventario(self.archivo)
                messagebox.showinfo("Éxito", "Producto guardado/modificado.")
                ventana.destroy()
            else:
                messagebox.showerror("Error", "No se pudo guardar/modificar el producto (ID duplicado o no existe).")
        except ValueError:
            messagebox.showerror("Error", "Datos inválidos.")

    def pedir_id(self, titulo):
        return simpledialog.askstring(titulo, "Ingrese el ID del producto:")

if __name__ == "__main__":
    root = Tk()
    interfaz = Interfaz(root)
    root.mainloop()