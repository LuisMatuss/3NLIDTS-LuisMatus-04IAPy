import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os

# Folio inicial
folio_actual = 1

# Crear ventana
ventana = tk.Tk()
ventana.configure(bg="#FFCCCC")
ventana.title("Formulario V1.0")

# Variable para RadioButton
var_genero = tk.IntVar()
var_genero.set(0)

# --- Funciones ---
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def guardar_valores():
    global folio_actual

    nombre = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad_text = tbEdad.get().strip()
    estatura_text = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    # Validación de campos vacíos
    if not all([nombre, apellidos, edad_text, estatura_text, telefono]):
        messagebox.showwarning("Campos incompletos", "Por favor completa todos los campos.")
        return

    # Validación de edad y estatura
    try:
        edad = int(edad_text)
        if edad <= 0:
            raise ValueError
    except:
        messagebox.showerror("Error", "Edad invalida. Ingresa un numero positivo.")
        tbEdad.focus()
        return

    try:
        estatura = float(estatura_text)
        if estatura <= 0:
            raise ValueError
    except:
        messagebox.showerror("Error", "Estatura invalida. Ingresa un numero positivo.")
        tbEstatura.focus()
        return

    # Validar teléfono solo números
    if not telefono.isdigit():
        messagebox.showerror("Error", "Telefono invalido. Solo se permiten numeros.")
        tbTelefono.focus()
        return

    # Género
    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    else:
        genero = "No especificado"

    fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    # Construir registro
    datos = (
        f"Folio: {folio_actual}\n"
        f"Nombre: {nombre}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}\n"
        f"Fecha/Hora: {fecha_hora}"
    )

    # Confirmación
    if not messagebox.askyesno("Confirmar registro", f"{datos}\n\nDeseas guardar este registro?"):
        return

    # Guardar en archivo TXT
    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    # Agregar al historial en tiempo real
    listboxHistorial.insert(tk.END, f"Folio {folio_actual}: {nombre} {apellidos} ({fecha_hora})")

    folio_actual += 1
    messagebox.showinfo("Exito", "Registro guardado con exito.")
    limpiar_campos()

# --- Labels y Entrys ---
lblNombre = tk.Label(ventana, text="Nombre:", bg="#FFCCCC")
lblNombre.pack()
tbNombre = tk.Entry(ventana)
tbNombre.pack()

lblApellidos = tk.Label(ventana, text="Apellidos:", bg="#FFCCCC")
lblApellidos.pack()
tbApellidos = tk.Entry(ventana)
tbApellidos.pack()

lblTelefono = tk.Label(ventana, text="Telefono:", bg="#FFCCCC")
lblTelefono.pack()
tbTelefono = tk.Entry(ventana)
tbTelefono.pack()

lblEdad = tk.Label(ventana, text="Edad:", bg="#FFCCCC")
lblEdad.pack()
tbEdad = tk.Entry(ventana)
tbEdad.pack()

lblEstatura = tk.Label(ventana, text="Estatura:", bg="#FFCCCC")
lblEstatura.pack()
tbEstatura = tk.Entry(ventana)
tbEstatura.pack()

lblGenero = tk.Label(ventana, text="Genero:", bg="#FFCCCC")
lblGenero.pack()
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1, bg="#FFCCCC")
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2, bg="#FFCCCC")
rbMujer.pack()

# --- Botones ---
btnBorrar = tk.Button(ventana, text="Borrar valores", command=limpiar_campos)
btnBorrar.pack()

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores)
btnGuardar.pack()

# --- Historial ---
lblHistorial = tk.Label(ventana, text="Historial de registros:", bg="#FFCCCC")
lblHistorial.pack()
listboxHistorial = tk.Listbox(ventana, width=80)
listboxHistorial.pack()

# --- Ejecutar ventana ---
ventana.mainloop()

