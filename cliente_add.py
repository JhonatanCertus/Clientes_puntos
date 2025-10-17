import os
import csv
import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

archivo = "clientes_pc01.csv"

def valida_dni(event=None):
    ndni = in_dni.get().strip()
    # ========================================================================
    # Valida si es número ====================================================
    if not ndni.isdigit():
        print(f"⚠️ {ndni} no es un DNI válido")
        return
    else:
        pass
    # ========================================================================
    # Valida si tiene 8 digitos ==============================================
    if len(ndni) != 8:
        print(f"⚠️ El DNI debe tener 8 dígitos")
    else:
        pass
    # ========================================================================

def registro():
    nombre = in_nombre.get().strip()                                     #.strip() sirve para eliminar los espacios en blanco al inicio y fin
    dni = in_dni.get().strip()    
    celular = in_celular.get().strip()

    if not nombre or not dni or not celular:
        print ("⚠️ Todos los campos son obligatorios")
        with open(archivo, "r", encoding="utf-8" ) as f:
            reader = csv.reader(f)
            for fila in reader:
                print(fila)
            return
            
    if not os.path.exists(archivo):                                         #si NO existe "archivo"...
        with open(archivo, "w", newline="", encoding="utf-8") as f:         #newline="" evita lineas vacias
            writer = csv.writer(f)
            writer.writerow(["nombre", "dni", "celular"])                   #entre comillas significa literalmente "nombre", "dni", "celular"
    else:                                                                   #si SI existe "archivo"
        with open(archivo, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([nombre, dni, celular])
            print(f"✅ Cliente registrado Correctamente: {nombre} - {dni}")
            in_nombre.delete(0,tk.END)
            in_dni.delete(0,tk.END)
            in_celular.delete(0,tk.END)

def limpiar():
    in_nombre.delete(0,tk.END)
    in_dni.delete(0,tk.END)
    in_celular.delete(0,tk.END)
    return

#def puntos():

# ============================================================
# GUI PRINCIPAL
# ============================================================
root = tk.Tk()
root.title("Registrar Clientes")
root.geometry("770x80")


# Label / Inputs del GUI
tk.Label(root, text="  Dni: ").grid(row=0, column=0, sticky="w")
in_dni = ttk.Entry(root, width=15)
in_dni.grid(row=0, column=1)

# ####################################################################################
# Validación al saltar a nombre
in_dni.bind("<FocusOut>", valida_dni)
# ####################################################################################

# ===== columna en blanco
tk.Label(root, text="").grid(row=0, column=2, sticky="w", padx=8)
# ===== nombre
tk.Label(root, text="Nombre: ").grid(row=0, column=3, sticky="w")
in_nombre = ttk.Entry(root, width=60)
in_nombre.grid(row=0, column=4)
# ===== columna en blanco
tk.Label(root, text="").grid(row=0, column=5, sticky="w", padx=8)
# ===== celular
tk.Label(root, text="Celular: ").grid(row=0, column=6, sticky="w")
in_celular = ttk.Entry(root, width=15)
in_celular.grid(row=0, column=7)

# Frame para crear una fila que ocupe 8 columnas y dentro de ahi ubiquemos botones centrados
frame_botones = tk.Frame(root)
frame_botones.grid(row=1, column=0, columnspan=8, pady=15)
# ===== boton registrar dentro del frame
btn_registrar = tk.Button(frame_botones, text="Registrar", command=registro)
btn_registrar.grid(row=0, column=0, padx=15)
# ===== boton limpiar dentro del frame
btn_limpiar = tk.Button(frame_botones, text="Limpiar", command=limpiar)
btn_limpiar.grid(row=0, column=1, padx=15)

root.mainloop()

#if __name__ == "__main__":                                                  #solo se ejecuta la funcion "def registro()" solo si el .py se ejecuta directamente
#   while True:
#        registro()




