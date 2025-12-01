import qrcode
import tkinter as tk
from tkinter import messagebox

def generate_qr():
    data = entry.get()
    if not data.strip():
        messagebox.showwarning("Input Error", "Por favor ingrese una URL o texto.")
        return
    qr = qrcode.make(data)
    qr.save('codigo_QR.png')
    messagebox.showinfo("Éxito", "Código QR generado y guardado como codigo_QR.png")

# Setup ventana
root = tk.Tk()
root.title("Generador de Código QR")

# Label y entry para input
label = tk.Label(root, text="Ingrese URL o texto:")
label.pack(pady=5)
entry = tk.Entry(root, width=50)
entry.pack(pady=5)

# Botón para generar QR
btn_generate = tk.Button(root, text="Generar Código QR", command=generate_qr)
btn_generate.pack(pady=10)

# Ejecutar interfaz
root.mainloop()



