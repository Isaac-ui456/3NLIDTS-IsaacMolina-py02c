import tkinter as tk
from tkinter import ttk
import random

# Ventana principal
raiz = tk.Tk()
raiz.title("Poemas Motivadores")
raiz.geometry("520x480")

# Etiqueta y entrada
Etiqueta1 = ttk.Label(raiz, text="Ingrese Nombre:")
Etiqueta1.place(x=120, y=100)

entrada = ttk.Entry(raiz)
entrada.place(x=120, y=130, width=200)

# Funcion para mostrar poema motivador
def mostrar_poema():
    nombre = entrada.get().strip()
    if not nombre:
        nombre = "amigo/a"

    poemas = [
        "{0}, cada dia es una nueva oportunidad,\ncon esfuerzo y fe todo es posible,\ntu luz puede brillar incluso en la oscuridad.".format(nombre),
        "{0}, nunca dudes de tu camino,\nlos obstaculos son maestros ocultos,\nque hacen mas fuerte tu destino.".format(nombre),
        "Recuerda {0}, la vida es un reto,\nno temas al fracaso,\npues cada intento te acerca al exito.".format(nombre),
        "Sonrie {0}, el mundo necesita tu energia,\ntu alegria es una chispa\nque puede encender la esperanza.".format(nombre),
        "{0}, no olvides que los suenos grandes\nnacen en corazones valientes,\ny se cumplen con pasos constantes.".format(nombre)
    ]

    ventana_poema = tk.Toplevel(raiz)
    ventana_poema.title("Poema para ti")
    ventana_poema.geometry("420x240")

    etiqueta_poema = ttk.Label(ventana_poema, text=random.choice(poemas), justify="left")
    etiqueta_poema.pack(padx=20, pady=20)

# Boton
boton = ttk.Button(raiz, text="Dame motivacion", command=mostrar_poema)
boton.place(x=120, y=170)

# Bucle principal
raiz.mainloop()