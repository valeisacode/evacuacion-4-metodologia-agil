import math
import tkinter as tk
from tkinter import messagebox


def distancia(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


def ruta_entrega(punto_inicio, destinos):
    # Ordenar destinos por distancia desde el punto de inicio
    destinos_ordenados = sorted(destinos, key=lambda p: distancia(punto_inicio, p))
    # Ruta: almacén -> destinos ordenados (más cercano a más lejano) -> almacén
    ruta = [punto_inicio] + destinos_ordenados + [punto_inicio]
    return ruta


class App:
    def __init__(self, master):
        self.master = master
        master.title("Sistema de Rutas de Entrega")

        tk.Label(master, text="Coordenadas Almacén (x,y):").grid(row=0, column=0, sticky="w")
        self.almacen_entry = tk.Entry(master)
        self.almacen_entry.grid(row=0, column=1)

        tk.Label(master, text="Coordenadas Destinos (x,y), uno por línea:").grid(row=1, column=0, sticky="nw")
        self.destinos_text = tk.Text(master, height=10, width=20)
        self.destinos_text.grid(row=1, column=1)

        self.calcular_button = tk.Button(master, text="Calcular Ruta Óptima", command=self.calcular_ruta)
        self.calcular_button.grid(row=2, column=0, columnspan=2, pady=10)

        self.result_text = tk.Text(master, height=10, width=40, state="disabled")
        self.result_text.grid(row=3, column=0, columnspan=2)

    def calcular_ruta(self):
        try:
            almacen_str = self.almacen_entry.get()
            almacen = tuple(map(float, almacen_str.split(',')))
        except:
            messagebox.showerror("Error", "Coordenadas de almacén inválidas. Ingrese en formato x,y")
            return

        destinos_raw = self.destinos_text.get("1.0", tk.END).strip().split('\n')
        destinos = []
        for d in destinos_raw:
            if d.strip():
                try:
                    coord = tuple(map(float, d.split(',')))
                    destinos.append(coord)
                except:
                    messagebox.showerror("Error", f"Coordenadas destino inválidas: {d}\nIngrese en formato x,y")
                    return
        if not destinos:
            messagebox.showerror("Error", "Debe ingresar al menos una coordenada destino.")
            return

        ruta = ruta_entrega(almacen, destinos)
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, "Ruta ordenada de entrega (de la más cercana a la más lejana):\n")
        for i, punto in enumerate(ruta):
            self.result_text.insert(tk.END, f"{i + 1}. {punto}\n")
        self.result_text.configure(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()





