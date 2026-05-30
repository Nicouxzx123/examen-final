import sqlite3
import tkinter as tk
from tkinter import messagebox

# conexion a la base de datos
conn = sqlite3.connect('inventario.db')
c = conn.cursor()

# crear tabla
c.execute('''
CREATE TABLE IF NOT EXISTS productos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    stock INTEGER NOT NULL,
    precio REAL NOT NULL,
    categoria TEXT NOT NULL
)
''')
conn.commit()

# funciones crud
def agregar():
    nombre = entry_nombre.get()
    stock = entry_stock.get()
    precio = entry_precio.get()
    categoria = entry_categoria.get()

    if nombre == "" or stock == "" or precio == "" or categoria == "":
        messagebox.showerror("error", "llena todos los campos")
        return

    c.execute('''
        insert into productos(nombre, stock, precio, categoria)
        values(?,?,?,?)
    ''', (nombre, stock, precio, categoria))

    conn.commit()
    messagebox.showinfo("ok", "producto agregado")

    limpiar_campos()
    listar()

def listar():
    lista.delete(0, tk.END)
    c.execute("select * from productos")
    productos = c.fetchall()

    for p in productos:
        lista.insert(tk.END, f"{p[0]} | {p[1]} | stock:{p[2]} | ${p[3]} | {p[4]}")

def eliminar():
    seleccionado = lista.get(tk.ACTIVE)

    if not seleccionado:
        return

    id_producto = seleccionado.split(" | ")[0]

    c.execute("delete from productos where id=?", (id_producto,))
    conn.commit()

    messagebox.showinfo("ok", "producto eliminado")
    listar()

def actualizar():
    seleccionado = lista.get(tk.ACTIVE)

    if not seleccionado:
        return

    id_producto = seleccionado.split(" | ")[0]

    c.execute('''
        update productos
        set nombre=?, stock=?, precio=?, categoria=?
        where id=?
    ''', (
        entry_nombre.get(),
        entry_stock.get(),
        entry_precio.get(),
        entry_categoria.get(),
        id_producto
    ))

    conn.commit()
    messagebox.showinfo("ok", "producto actualizado")
    listar()

def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_stock.delete(0, tk.END)
    entry_precio.delete(0, tk.END)
    entry_categoria.delete(0, tk.END)

# ventana
ventana = tk.Tk()
ventana.title("inventario")
ventana.geometry("500x500")

# entradas
tk.Label(ventana, text="nombre").pack()
entry_nombre = tk.Entry(ventana)
entry_nombre.pack()

tk.Label(ventana, text="stock").pack()
entry_stock = tk.Entry(ventana)
entry_stock.pack()

tk.Label(ventana, text="precio").pack()
entry_precio = tk.Entry(ventana)
entry_precio.pack()

tk.Label(ventana, text="categoria").pack()
entry_categoria = tk.Entry(ventana)
entry_categoria.pack()

# botones
tk.Button(ventana, text="agregar", command=agregar).pack(pady=5)
tk.Button(ventana, text="actualizar", command=actualizar).pack(pady=5)
tk.Button(ventana, text="eliminar", command=eliminar).pack(pady=5)
tk.Button(ventana, text="listar", command=listar).pack(pady=5)

# lista
lista = tk.Listbox(ventana, width=60)
lista.pack(pady=10)

listar()

ventana.mainloop()

conn.close()