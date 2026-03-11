import mysql.connector
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

#configuraciones para conectarse al servidor
config = {
    'user' : 'root',
    'password' : '',
    'host' : 'localhost',
    'database' : 'inventario',
    'raise_on_warnings': True
}

#try catch para verificar la conexion al servidor
try:
    
    con = mysql.connector.connect(**config)
    cursor = con.cursor()
    print('connection OK')

except mysql.connector.Error as err:
    messagebox.showinfo("Error", f"Error: {err}")
    print(f"Error: {err}")



#clase con la lista de querys que se van a usar en el codigo
class query_list:
    bookList = 'select * from libros'
    bookAdd = 'insert into libros values (%s, %s, %s)'

root = tk.Tk()
cursor = con.cursor()
cursor.execute(query_list.bookList)
flag = False    
rows = cursor.fetchall()
cols = [description[0] for description in cursor.description]
frame = tk.Frame(root)
frame.pack(side='bottom', padx= 10, pady=10, fill='both', expand=True)
tree = ttk.Treeview(frame, columns=cols, show="headings")

def botones():
    label1 = tk.Label(root, text='inventario')
    label1.place(x=12, y=5)

    label =tk.Label(root)
    label.pack(side='top', expand=False, fill='none', anchor='nw', padx=10)

    boton1 = tk.Button(root, text='Añadir libro', command=Añadir_libro)
    boton1.place(x=666, y=2)
        
    boton2 = tk.Button(root, text='Actualizar', command=tabla)
    boton2.place(x=601, y=2)

    #boton3 = tk.Button(root, text='eliminar')
    #boton3.pack(side='top', expand=False, fill="none", anchor="n")

def tabla():
    try:
        for item in tree.get_children():
            tree.delete(item)
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        tree.pack(expand=True, fill='both')

        for row in rows:
            tree.insert("", "end", values=row)

    except:
        messagebox.showinfo("Error", "Error: no hay conexion con la base de datos")

def Añadir_libro():
    root.attributes('-disabled', 1)
    window1 = tk.Toplevel()
    window1.title('')
    window1.geometry('600x90')
    window1.resizable(False, False)
    frame1 = tk.Frame(window1, width=325)

    frame1.pack(side=tk.LEFT, fill=tk.Y)

    label = ttk.Label(frame1, text='Titulo: ')
    text1= tk.Entry(frame1, width=40)
    label.place(x=10, y=10)
    text1.place(x=80, y=10)

    label = ttk.Label(frame1, text='Autor: ')
    text2= tk.Entry(frame1, width=40)
    label.place(x=10, y=35)
    text2.place(x=80, y=35)

    label = ttk.Label(frame1, text='Unidades: ')
    text3= tk.Entry(frame1, width=40)
    label.place(x=10, y=60)
    text3.place(x=80, y=60)

    frame = tk.Frame(window1, bg='lightblue')
    frame.pack(padx=10, pady=10, side=tk.LEFT, fill=tk.BOTH, expand=True)

    def limpiar_campos():
        text1.delete(0, tk.END)
        text2.delete(0, tk.END)
        text3.delete(0, tk.END)
    
    def guardar_libro():

        try:
            datos_libros = [text1.get(), text2.get(), int(text3.get())]
            if not datos_libros:
                messagebox.showerror("Error", "Llene los campos")
            else:
                messagebox.showinfo("")
        except ValueError:
            messagebox.showerror("Error", "digite un numero entero")
        finally:
            limpiar_campos()
                
    limpiar = tk.Button(frame, text='Limpiar\nCampos', command=limpiar_campos)
    limpiar.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)

    guardar = tk.Button(frame, text='Guardar', command=guardar_libro)
    guardar.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

    cancelar = tk.Button(frame, text='Cancelar')
    cancelar.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH, before=guardar)

    def close():
        root.attributes('-disabled', 0)
        window1.destroy()
    
    window1.protocol("WM_DELETE_WINDOW", close)


def Actualizar():
    try:
    
        con = mysql.connector.connect(**config)

        cursor = con.cursor()
        print('connection OK')

    except mysql.connector.Error as err:
        messagebox.showinfo("Error", f"Error: {err}")
        print(f"Error: {err}")
    
    tabla()

    #iniciamos la ventana principal
def Window():
    root.title('Inventario')
    root.geometry('750x450')
    root.resizable(False, False)
    botones()
    tabla()

    root.mainloop()

Window()
con.close()