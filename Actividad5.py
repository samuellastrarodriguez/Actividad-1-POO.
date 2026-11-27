#8.4

import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from enum import Enum


class TipoCargo(Enum):
    DIRECTIVO = "DIRECTIVO"
    ESTRATEGICO = "ESTRATÉGICO"
    OPERATIVO = "OPERATIVO"


class TipoGenero(Enum):
    MASCULINO = "MASCULINO"
    FEMENINO = "FEMENINO"


class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia,
                 dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nomina(self):
        return ((self.salario_dia * self.dias_trabajados)
                + self.otros_ingresos - self.pagos_salud - self.aporte_pensiones)


class ListaEmpleados:
    def __init__(self):
        self.lista = []
        self.total_nomina = 0.0

    def agregar_empleado(self, empleado):
        self.lista.append(empleado)

    def calcular_total_nomina(self):
        self.total_nomina = sum(e.calcular_nomina() for e in self.lista)
        return self.total_nomina

    def obtener_matriz(self):
        datos = []
        self.total_nomina = 0.0
        for e in self.lista:
            sueldo = e.calcular_nomina()
            datos.append((e.nombre, e.apellidos, f"{sueldo:.2f}"))
            self.total_nomina += sueldo
        return datos

    def convertir_texto(self):
        texto = ""
        for e in self.lista:
            texto += (
                f"Nombre = {e.nombre}\n"
                f"Apellidos = {e.apellidos}\n"
                f"Cargo = {e.cargo.value}\n"
                f"Género = {e.genero.value}\n"
                f"Salario = ${e.salario_dia}\n"
                f"Días trabajados = {e.dias_trabajados}\n"
                f"Otros ingresos = ${e.otros_ingresos}\n"
                f"Pagos salud = ${e.pagos_salud}\n"
                f"Aportes pensiones = ${e.aporte_pensiones}\n"
                f"---------\n"
            )
        texto += f"Total nómina = ${self.calcular_total_nomina():.2f}\n"
        return texto


class VentanaAgregarEmpleado(tk.Toplevel):
    def __init__(self, master, lista_empleados):
        super().__init__(master)
        self.lista = lista_empleados
        self.title("Agregar Empleado")
        self.geometry("330x380")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        tk.Label(self, text="Nombre:").place(x=20, y=20)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.place(x=170, y=20, width=130)

        tk.Label(self, text="Apellidos:").place(x=20, y=50)
        self.campo_apellidos = tk.Entry(self)
        self.campo_apellidos.place(x=170, y=50, width=130)

        tk.Label(self, text="Cargo:").place(x=20, y=80)
        self.campo_cargo = ttk.Combobox(
            self, values=["Directivo", "Estratégico", "Operativo"], state="readonly"
        )
        self.campo_cargo.current(0)
        self.campo_cargo.place(x=170, y=80, width=130)

        tk.Label(self, text="Género:").place(x=20, y=115)
        self.var_genero = tk.StringVar(value="Masculino")
        tk.Radiobutton(self, text="Masculino", variable=self.var_genero, value="Masculino").place(x=170, y=110)
        tk.Radiobutton(self, text="Femenino", variable=self.var_genero, value="Femenino").place(x=170, y=135)

        tk.Label(self, text="Salario por día:").place(x=20, y=170)
        self.campo_salario_dia = tk.Entry(self)
        self.campo_salario_dia.place(x=170, y=170, width=130)

        tk.Label(self, text="Días trabajados al mes:").place(x=20, y=200)
        self.var_dias = tk.IntVar(value=30)
        self.campo_numero_dias = tk.Spinbox(self, from_=1, to=31, textvariable=self.var_dias)
        self.campo_numero_dias.place(x=170, y=200, width=50)

        tk.Label(self, text="Otros ingresos:").place(x=20, y=230)
        self.campo_otros_ingresos = tk.Entry(self)
        self.campo_otros_ingresos.place(x=170, y=230, width=130)

        tk.Label(self, text="Pagos por salud:").place(x=20, y=260)
        self.campo_aportes_salud = tk.Entry(self)
        self.campo_aportes_salud.place(x=170, y=260, width=130)

        tk.Label(self, text="Aportes pensiones:").place(x=20, y=290)
        self.campo_pensiones = tk.Entry(self)
        self.campo_pensiones.place(x=170, y=290, width=130)

        tk.Button(self, text="Agregar", command=self.anadir_empleado).place(x=40, y=330, width=100)
        tk.Button(self, text="Borrar", command=self.limpiar_campos).place(x=180, y=330, width=100)

    def limpiar_campos(self):
        self.campo_nombre.delete(0, tk.END)
        self.campo_apellidos.delete(0, tk.END)
        self.campo_salario_dia.delete(0, tk.END)
        self.var_dias.set(30)
        self.campo_otros_ingresos.delete(0, tk.END)
        self.campo_aportes_salud.delete(0, tk.END)
        self.campo_pensiones.delete(0, tk.END)

    def anadir_empleado(self):
        cargo_texto = self.campo_cargo.get()
        if cargo_texto == "Directivo":
            tipo_c = TipoCargo.DIRECTIVO
        elif cargo_texto == "Estratégico":
            tipo_c = TipoCargo.ESTRATEGICO
        else:
            tipo_c = TipoCargo.OPERATIVO

        tipo_g = TipoGenero.MASCULINO if self.var_genero.get() == "Masculino" else TipoGenero.FEMENINO

        try:
            nombre = self.campo_nombre.get().strip()
            apellidos = self.campo_apellidos.get().strip()
            if not nombre or not apellidos:
                raise ValueError("Campos de texto vacíos")

            salario_dia = float(self.campo_salario_dia.get())
            dias = int(self.campo_numero_dias.get())
            if not (1 <= dias <= 31):
                raise ValueError("Días fuera de rango")
            otros_ingresos = float(self.campo_otros_ingresos.get())
            pagos_salud = float(self.campo_aportes_salud.get())
            pensiones = float(self.campo_pensiones.get())

            empleado = Empleado(
                nombre, apellidos, tipo_c, tipo_g,
                salario_dia, dias, otros_ingresos, pagos_salud, pensiones
            )
            self.lista.agregar_empleado(empleado)
            messagebox.showinfo("Mensaje", "El empleado ha sido agregado", parent=self)
            self.limpiar_campos()
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número", parent=self)


class VentanaNomina(tk.Toplevel):
    def __init__(self, master, lista_empleados):
        super().__init__(master)
        self.lista = lista_empleados
        self.title("Nómina de Empleados")
        self.geometry("380x260")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        tk.Label(self, text="Lista de empleados:").place(x=20, y=10)

        columnas = ("NOMBRE", "APELLIDOS", "SUELDO")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=6)
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=110, anchor="center")

        for fila in self.lista.obtener_matriz():
            self.tabla.insert("", tk.END, values=fila)

        self.tabla.place(x=20, y=40, width=340, height=140)

        tk.Label(
            self,
            text=f"Total nómina mensual = ${self.lista.total_nomina:.2f}"
        ).place(x=20, y=200)


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.empleados = ListaEmpleados()
        self.title("Nómina")
        self.geometry("280x380")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        barra_menu = tk.Menu(self)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Agregar empleado", command=self.abrir_agregar)
        menu_opciones.add_command(label="Calcular nómina", command=self.abrir_nomina)
        menu_opciones.add_separator()
        menu_opciones.add_command(label="Guardar archivo", command=self.guardar_archivo)

        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.config(menu=barra_menu)

    def abrir_agregar(self):
        VentanaAgregarEmpleado(self, self.empleados)

    def abrir_nomina(self):
        VentanaNomina(self, self.empleados)

    def guardar_archivo(self):
        directorio = filedialog.askdirectory(title="Seleccione la carpeta destino")
        if directorio:
            try:
                contenido = self.empleados.convertir_texto()
                ruta_archivo = os.path.join(directorio, "Nómina.txt")
                with open(ruta_archivo, "w", encoding="utf-8") as archivo:
                    archivo.write(contenido)
                messagebox.showinfo(
                    "Mensaje",
                    f"El archivo de la nómina Nómina.txt se ha creado en {os.path.basename(directorio)}"
                )
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo: {e}")


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()

#8.5

import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime


class Huesped:
    def __init__(self, nombres, apellidos, documento_identidad):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_ingreso = None
        self.fecha_salida = None

    def set_fecha_ingreso(self, fecha):
        self.fecha_ingreso = fecha

    def set_fecha_salida(self, fecha):
        self.fecha_salida = fecha

    def obtener_dias_alojamiento(self):
        return (self.fecha_salida - self.fecha_ingreso).days


class Habitacion:
    def __init__(self, numero_habitacion, disponible, precio_dia):
        self.numero_habitacion = numero_habitacion
        self.disponible = disponible
        self.precio_dia = precio_dia
        self.huesped = None


class Hotel:
    def __init__(self):
        self.lista_habitaciones = []
        for i in range(1, 11):
            precio = 120000 if i <= 5 else 160000
            self.lista_habitaciones.append(Habitacion(i, True, precio))

    def buscar_fecha_ingreso_habitacion(self, numero):
        for hab in self.lista_habitaciones:
            if hab.numero_habitacion == numero and hab.huesped:
                return hab.huesped.fecha_ingreso.strftime("%Y-%m-%d")
        return ""

    def buscar_habitacion_ocupada(self, numero):
        for hab in self.lista_habitaciones:
            if hab.numero_habitacion == numero and not hab.disponible:
                return True
        return False


class VentanaIngreso(tk.Toplevel):
    def __init__(self, master, hotel, numero_habitacion):
        super().__init__(master)
        self.hotel = hotel
        self.numero_habitacion_reservada = numero_habitacion
        self.title("Ingreso")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        # Uso de grid (equivalente a GridBagLayout)
        pad = {"padx": 6, "pady": 4}

        tk.Label(self, text=f"Habitación: {self.numero_habitacion_reservada}", font=("Arial", 10, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", **pad
        )

        tk.Label(self, text="Fecha (aaaa-mm-dd):").grid(row=1, column=0, sticky="w", **pad)
        self.campo_fecha_ingreso = tk.Entry(self)
        self.campo_fecha_ingreso.grid(row=1, column=1, sticky="ew", **pad)

        tk.Label(self, text="Huésped", font=("Arial", 10, "bold")).grid(
            row=2, column=0, columnspan=2, sticky="w", **pad
        )

        tk.Label(self, text="Nombre:").grid(row=3, column=0, sticky="w", **pad)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.grid(row=3, column=1, sticky="ew", **pad)

        tk.Label(self, text="Apellidos:").grid(row=4, column=0, sticky="w", **pad)
        self.campo_apellidos = tk.Entry(self)
        self.campo_apellidos.grid(row=4, column=1, sticky="ew", **pad)

        tk.Label(self, text="Doc. Identidad:").grid(row=5, column=0, sticky="w", **pad)
        self.campo_documento = tk.Entry(self)
        self.campo_documento.grid(row=5, column=1, sticky="ew", **pad)

        tk.Button(self, text="Aceptar", command=self.registrar_ingreso).grid(row=6, column=0, sticky="ew", **pad)
        tk.Button(self, text="Cancelar", command=self.destroy).grid(row=6, column=1, sticky="ew", **pad)

    def registrar_ingreso(self):
        fecha_str = self.campo_fecha_ingreso.get().strip()
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        doc_str = self.campo_documento.get().strip()

        try:
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Mensaje", "La fecha no está en el formato solicitado (aaaa-mm-dd)", parent=self)
            return

        try:
            if not nombre or not apellidos:
                raise ValueError("Campos obligatorios vacíos")
            documento = int(doc_str)
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número", parent=self)
            return

        for hab in self.hotel.lista_habitaciones:
            if hab.numero_habitacion == self.numero_habitacion_reservada:
                huesped = Huesped(nombre, apellidos, documento)
                huesped.set_fecha_ingreso(fecha)
                hab.huesped = huesped
                hab.disponible = False
                messagebox.showinfo("Mensaje", "El huésped ha sido registrado", parent=self)
                self.destroy()
                break


class VentanaHabitaciones(tk.Toplevel):
    def __init__(self, master, hotel):
        super().__init__(master)
        self.hotel = hotel
        self.title("Habitaciones")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        frame_habs = tk.Frame(self, padx=15, pady=15)
        frame_habs.pack()

        for idx, hab in enumerate(self.hotel.lista_habitaciones):
            fila = (idx // 5) * 2
            col = idx % 5
            estado = "Disponible" if hab.disponible else "No disponible"

            tk.Label(frame_habs, text=f"Habitación {hab.numero_habitacion}", font=("Arial", 9, "bold")).grid(
                row=fila, column=col, padx=18, pady=(8, 0)
            )
            tk.Label(frame_habs, text=estado).grid(
                row=fila + 1, column=col, padx=18, pady=(0, 12)
            )

        frame_inferior = tk.Frame(self, padx=15, pady=10)
        frame_inferior.pack()

        tk.Label(frame_inferior, text="Habitación a reservar:").grid(row=0, column=0, padx=5)
        self.var_hab = tk.IntVar(value=1)
        self.spinner_hab = tk.Spinbox(frame_inferior, from_=1, to=10, textvariable=self.var_hab, width=5)
        self.spinner_hab.grid(row=0, column=1, padx=5)
        tk.Button(frame_inferior, text="Aceptar", command=self.seleccionar_habitacion, width=12).grid(
            row=0, column=2, padx=15
        )

    def seleccionar_habitacion(self):
        try:
            numero = int(self.spinner_hab.get())
            if not (1 <= numero <= 10):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Número de habitación inválido", parent=self)
            return

        if not self.hotel.buscar_habitacion_ocupada(numero):
            self.destroy()
            VentanaIngreso(self.master, self.hotel, numero)
        else:
            messagebox.showinfo("Mensaje", "La habitación está ocupada", parent=self)


class VentanaSalida(tk.Toplevel):
    def __init__(self, master, hotel, numero_habitacion):
        super().__init__(master)
        self.hotel = hotel
        self.numero_habitacion = numero_habitacion
        self.habitacion_ocupada = next(
            h for h in self.hotel.lista_habitaciones if h.numero_habitacion == numero_habitacion
        )
        self.title("Salida huéspedes")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        pad = {"padx": 10, "pady": 4}
        fecha_ing = self.hotel.buscar_fecha_ingreso_habitacion(self.numero_habitacion)

        tk.Label(self, text=f"Habitación: {self.numero_habitacion}", font=("Arial", 10, "bold")).grid(
            row=0, column=0, sticky="w", **pad
        )
        tk.Label(self, text=f"Fecha de ingreso: {fecha_ing}").grid(row=1, column=0, sticky="w", **pad)
        tk.Label(self, text="Fecha de salida (aaaa-mm-dd):").grid(row=2, column=0, sticky="w", **pad)

        self.campo_fecha_salida = tk.Entry(self, width=25)
        self.campo_fecha_salida.grid(row=3, column=0, sticky="ew", **pad)

        tk.Button(self, text="Calcular", command=self.calcular_estadia).grid(row=4, column=0, sticky="ew", **pad)

        self.lbl_dias = tk.Label(self, text="Cantidad de días: ")
        self.lbl_dias.grid(row=5, column=0, sticky="w", **pad)

        self.lbl_total = tk.Label(self, text="Total: $")
        self.lbl_total.grid(row=6, column=0, sticky="w", **pad)

        self.btn_registrar_salida = tk.Button(
            self, text="Registrar salida", command=self.registrar_salida, state="disabled"
        )
        self.btn_registrar_salida.grid(row=7, column=0, sticky="ew", **pad)

    def calcular_estadia(self):
        fecha_str = self.campo_fecha_salida.get().strip()
        try:
            fecha_salida = datetime.strptime(fecha_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Mensaje", "La fecha no está en el formato solicitado (aaaa-mm-dd)", parent=self)
            return

        huesped = self.habitacion_ocupada.huesped
        if huesped.fecha_ingreso < fecha_salida:
            huesped.set_fecha_salida(fecha_salida)
            dias = huesped.obtener_dias_alojamiento()
            total = dias * self.habitacion_ocupada.precio_dia
            self.lbl_dias.config(text=f"Cantidad de días: {dias}")
            self.lbl_total.config(text=f"Total: ${total:.2f}")
            self.btn_registrar_salida.config(state="normal")
        else:
            messagebox.showerror("Mensaje", "La fecha de salida es menor o igual que la de ingreso", parent=self)

    def registrar_salida(self):
        self.habitacion_ocupada.huesped = None
        self.habitacion_ocupada.disponible = True
        messagebox.showinfo("Mensaje", "Se ha registrado la salida del huésped", parent=self)
        self.destroy()


class VentanaPrincipal(tk.Tk):
    def __init__(self, hotel):
        super().__init__()
        self.hotel = hotel
        self.title("Hotel")
        self.geometry("280x380")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        barra_menu = tk.Menu(self)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Consultar habitaciones", command=self.consultar_habitaciones)
        menu_opciones.add_command(label="Salida de huéspedes", command=self.salida_huespedes)

        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.config(menu=barra_menu)

    def consultar_habitaciones(self):
        VentanaHabitaciones(self, self.hotel)

    def salida_huespedes(self):
        entrada = simpledialog.askstring("Salida de huéspedes", "Ingrese número de habitación:", parent=self)
        if entrada is None:
            return
        try:
            numero = int(entrada)
            if numero < 1 or numero > 10:
                messagebox.showinfo("Mensaje", "El número de habitación debe estar entre 1 y 10")
            elif self.hotel.buscar_habitacion_ocupada(numero):
                VentanaSalida(self, self.hotel, numero)
            else:
                messagebox.showinfo("Mensaje", "La habitación ingresada no ha sido ocupada")
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número")


if __name__ == "__main__":
    mi_hotel = Hotel()
    app = VentanaPrincipal(mi_hotel)
    app.mainloop()