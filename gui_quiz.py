import tkinter as tk
from tkinter import messagebox
import random

# =========================
# CLASE PREGUNTA
# =========================
class Pregunta:
    def __init__(self, texto, opciones, respuesta_correcta, explicacion):
        self.texto = texto
        self.opciones = opciones
        self.respuesta_correcta = respuesta_correcta
        self.explicacion = explicacion


# =========================
# PERFIL USUARIO
# =========================
class PerfilUsuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.progreso = {}

    def registrar(self, categoria, correcto):
        if categoria not in self.progreso:
            self.progreso[categoria] = {"correctas": 0, "total": 0}

        self.progreso[categoria]["total"] += 1
        if correcto:
            self.progreso[categoria]["correctas"] += 1

    def resumen(self):
        texto = "📊 Perfil:\n"
        for cat, datos in self.progreso.items():
            porcentaje = (datos["correctas"] / datos["total"]) * 100
            texto += f"{cat}: {porcentaje:.1f}%\n"
        return texto


# =========================
# JUEGO GUI
# =========================
class JuegoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz PRO")
        self.root.geometry("550x450")
        self.root.configure(bg="#1e1e2f")

        self.frame = tk.Frame(root, bg="#1e1e2f")
        self.frame.pack(expand=True)

        self.perfil = None
        self.categoria = ""
        self.preguntas = []
        self.indice = 0
        self.puntaje = 0

        self.mostrar_inicio()

    # =========================
    def mostrar_inicio(self):
        self.limpiar()

        tk.Label(self.frame, text="QUIZ PRO",
                 font=("Arial", 18, "bold"),
                 fg="white", bg="#1e1e2f").pack(pady=20)

        self.entry_nombre = tk.Entry(self.frame)
        self.entry_nombre.pack(pady=10)
        self.entry_nombre.insert(0, "Tu nombre")

        tk.Button(self.frame, text="Continuar",
                  command=self.seleccionar_categoria).pack(pady=10)

    # =========================
    def seleccionar_categoria(self):
        self.perfil = PerfilUsuario(self.entry_nombre.get())

        self.limpiar()

        categorias = ["Aritmética", "Álgebra", "Geometría", "Computación", "Inglés"]

        for cat in categorias:
            tk.Button(self.frame, text=cat,
                      command=lambda c=cat: self.iniciar_juego(c)).pack(pady=5)

    # =========================
    def iniciar_juego(self, categoria):
        self.categoria = categoria
        self.indice = 0
        self.puntaje = 0
        self.cargar_preguntas()
        self.mostrar_pregunta()

    # =========================
    # GENERAR PREGUNTAS SIN REPETIR
    # =========================
    def cargar_preguntas(self):
        self.preguntas = []
        usadas = set()

        # ARITMÉTICA
        if self.categoria == "Aritmética":
            while len(self.preguntas) < 30:
                tipo = random.choice(["+", "-", "*", "/"])

                if tipo == "+":
                    a, b = random.randint(1, 50), random.randint(1, 50)
                    resultado = a + b
                    texto = f"{a} + {b}"

                elif tipo == "-":
                    a, b = random.randint(20, 100), random.randint(1, 20)
                    resultado = a - b
                    texto = f"{a} - {b}"

                elif tipo == "*":
                    a, b = random.randint(1, 12), random.randint(1, 12)
                    resultado = a * b
                    texto = f"{a} x {b}"

                else:
                    b = random.randint(1, 10)
                    resultado = random.randint(1, 10)
                    a = b * resultado
                    texto = f"{a} / {b}"

                if texto in usadas:
                    continue

                usadas.add(texto)

                opciones = [
                    str(resultado),
                    str(resultado + 1),
                    str(resultado - 1)
                ]

                random.shuffle(opciones)

                self.preguntas.append(
                    Pregunta(texto, opciones, str(resultado),
                             f"Resultado correcto: {resultado}")
                )

        # ÁLGEBRA
        elif self.categoria == "Álgebra":
            while len(self.preguntas) < 30:
                x = random.randint(1, 20)
                b = random.randint(1, 20)
                resultado = x + b
                texto = f"x + {b} = {resultado}"

                if texto in usadas:
                    continue

                usadas.add(texto)

                opciones = [str(x), str(x+1), str(x-1)]
                random.shuffle(opciones)

                self.preguntas.append(
                    Pregunta(texto, opciones, str(x),
                             f"x = {resultado} - {b}")
                )

        # OTRAS CATEGORÍAS
        else:
            base = [
                ("Python es?", ["Lenguaje", "Hardware", "Red"], "Lenguaje"),
                ("CPU?", ["Procesador", "Memoria", "Pantalla"], "Procesador"),
                ("Hello?", ["Hola", "Adiós", "Gracias"], "Hola"),
                ("Triángulo lados?", ["3", "4", "5"], "3")
            ]

            while len(self.preguntas) < 30:
                texto, opciones, correcta = random.choice(base)

                if texto in usadas:
                    continue

                usadas.add(texto)

                self.preguntas.append(
                    Pregunta(texto, opciones, correcta, "Dato básico")
                )

    # =========================
    def mostrar_pregunta(self):
        self.limpiar()

        if self.indice < len(self.preguntas):
            p = self.preguntas[self.indice]

            tk.Label(self.frame, text=p.texto,
                     fg="white", bg="#1e1e2f").pack(pady=20)

            for i, opcion in enumerate(p.opciones):
                tk.Button(self.frame, text=opcion,
                          command=lambda i=i: self.verificar(i)).pack(pady=5)
        else:
            self.mostrar_resultado()

    def verificar(self, i):
        p = self.preguntas[self.indice]

        if p.opciones[i] == p.respuesta_correcta:
            self.puntaje += 1
        else:
            messagebox.showinfo("Error",
                                f"Correcta: {p.respuesta_correcta}\n{p.explicacion}")

        self.perfil.registrar(self.categoria, True)
        self.indice += 1
        self.mostrar_pregunta()

    def mostrar_resultado(self):
        self.limpiar()

        porcentaje = (self.puntaje / len(self.preguntas)) * 100

        estado = "APROBADO" if porcentaje >= 90 else "REPROBADO"

        tk.Label(self.frame,
                 text=f"{porcentaje:.1f}% - {estado}",
                 fg="white", bg="#1e1e2f").pack(pady=20)

        tk.Label(self.frame,
                 text=self.perfil.resumen(),
                 fg="white", bg="#1e1e2f").pack(pady=10)

        tk.Button(self.frame, text="Reiniciar",
                  command=self.mostrar_inicio).pack(pady=10)

    def limpiar(self):
        for widget in self.frame.winfo_children():
            widget.destroy()


# =========================
if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoGUI(root)
    root.mainloop()