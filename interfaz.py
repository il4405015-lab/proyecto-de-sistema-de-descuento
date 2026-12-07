import os
import tkinter as tk
from tkinter import ttk
from pyswip import Prolog

# ---------- Motor Prolog ----------
prolog = Prolog()
prolog.consult(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reglas.pl"))

MEDICAMENTOS = {
    m["N"]: m["T"] for m in prolog.query("medicamento(N, T)")
}


def decidir(edad, empleado, compras_mes, medicamento, receta):
    list(prolog.query("retractall(cliente(actual,_,_,_))"))
    list(prolog.query("retractall(compra(actual,_,_,_))"))
    prolog.assertz(f"cliente(actual, {int(edad)}, {empleado}, {int(compras_mes)})")
    prolog.assertz(f"compra(actual, actual, {medicamento}, {receta})")
    return str(list(prolog.query("resultado(actual, R)"))[0]["R"])


TEXTOS = {
    "ninguno": ("Sin descuento", "#c0392b"),
    "base": ("Descuento base", "#2471a3"),
    "base_mas_adicional": ("Descuento base + adicional mensual", "#1e8449"),
}

# ---------- Interfaz ----------
root = tk.Tk()
root.title("Descuentos de la farmacia")
root.resizable(False, False)

frm = ttk.Frame(root, padding=20)
frm.grid()

ttk.Label(frm, text="Sistema de descuentos", font=("Segoe UI", 15, "bold")).grid(
    row=0, column=0, columnspan=2, pady=(0, 15)
)

edad = tk.IntVar(value=30)
compras = tk.IntVar(value=0)
empleado = tk.StringVar(value="no")
receta = tk.StringVar(value="no")
medicamento = tk.StringVar(value=list(MEDICAMENTOS)[0])
tipo_txt = tk.StringVar()

ttk.Label(frm, text="Edad del cliente:").grid(row=1, column=0, sticky="w", pady=5)
ttk.Spinbox(frm, from_=0, to=120, textvariable=edad, width=8).grid(row=1, column=1, sticky="w")

ttk.Label(frm, text="Compras en el mes:").grid(row=2, column=0, sticky="w", pady=5)
ttk.Spinbox(frm, from_=0, to=500, textvariable=compras, width=8).grid(row=2, column=1, sticky="w")

ttk.Label(frm, text="¿Es empleado?").grid(row=3, column=0, sticky="w", pady=5)
f1 = ttk.Frame(frm); f1.grid(row=3, column=1, sticky="w")
ttk.Radiobutton(f1, text="Sí", variable=empleado, value="si").pack(side="left")
ttk.Radiobutton(f1, text="No", variable=empleado, value="no").pack(side="left", padx=10)

ttk.Label(frm, text="Medicamento:").grid(row=4, column=0, sticky="w", pady=5)
cb = ttk.Combobox(frm, textvariable=medicamento, values=list(MEDICAMENTOS),
                  state="readonly", width=18)
cb.grid(row=4, column=1, sticky="w")

ttk.Label(frm, text="Tipo:").grid(row=5, column=0, sticky="w")
ttk.Label(frm, textvariable=tipo_txt, foreground="#555").grid(row=5, column=1, sticky="w")


def actualizar_tipo(*_):
    t = MEDICAMENTOS[medicamento.get()]
    tipo_txt.set("Venta libre" if t == "venta_libre" else "Bajo receta")


cb.bind("<<ComboboxSelected>>", actualizar_tipo)
actualizar_tipo()

ttk.Label(frm, text="¿Presenta receta?").grid(row=6, column=0, sticky="w", pady=5)
f2 = ttk.Frame(frm); f2.grid(row=6, column=1, sticky="w")
ttk.Radiobutton(f2, text="Sí", variable=receta, value="si").pack(side="left")
ttk.Radiobutton(f2, text="No", variable=receta, value="no").pack(side="left", padx=10)

resultado_lbl = tk.Label(frm, text="", font=("Segoe UI", 13, "bold"), pady=12)
resultado_lbl.grid(row=8, column=0, columnspan=2)


def evaluar():
    try:
        r = decidir(edad.get(), empleado.get(), compras.get(), medicamento.get(), receta.get())
    except tk.TclError:
        resultado_lbl.config(text="Revisa edad y compras (deben ser números)", fg="#c0392b")
        return
    texto, color = TEXTOS[r]
    resultado_lbl.config(text=texto, fg=color)


ttk.Button(frm, text="Evaluar descuento", command=evaluar).grid(
    row=7, column=0, columnspan=2, pady=(10, 0), ipadx=10
)

root.mainloop()
