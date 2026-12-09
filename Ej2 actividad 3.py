
import tkinter as tk
from tkinter import messagebox
import math


#Clase Figura
class FiguraGeometrica:
    def __init__(self):
        self.volumen=0
        self.superficie=0

    def set_volumen(self,volumen):
        self.volumen=volumen

    def set_superficie(self,superficie):
        self.superficie=superficie

    def get_volumen(self):
        return self.volumen

    def get_superficie(self):
        return self.superficie


#Clase Cilindro
class Cilindro(FiguraGeometrica):
    def __init__(self,radio,altura):
        super().__init__()
        self.radio=radio
        self.altura=altura
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return math.pi*self.radio**2*self.altura

    def calcular_superficie(self):
        return 2*math.pi*self.radio*self.altura+2*math.pi*self.radio**2


#Clase Esfera
class Esfera(FiguraGeometrica):
    def __init__(self,radio):
        super().__init__()
        self.radio=radio
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return (4/3)*math.pi*self.radio**3

    def calcular_superficie(self):
        return 4*math.pi*self.radio**2


#Clase Piramide
class Piramide(FiguraGeometrica):
    def __init__(self,base,altura,apotema):
        super().__init__()
        self.base=base
        self.altura=altura
        self.apotema=apotema
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return (self.base**2*self.altura)/3

    def calcular_superficie(self):
        return self.base**2+2*self.base*self.apotema


#Clase Cubo
class Cubo(FiguraGeometrica):
    def __init__(self,lado):
        super().__init__()
        self.lado=lado
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return self.lado**3

    def calcular_superficie(self):
        return 6*self.lado**2


#Clase Prisma
class Prisma(FiguraGeometrica):
    def __init__(self,largo,ancho,altura):
        super().__init__()
        self.largo=largo
        self.ancho=ancho
        self.altura=altura
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return self.largo*self.ancho*self.altura

    def calcular_superficie(self):
        return 2*(self.largo*self.ancho+self.largo*self.altura+self.ancho*self.altura)


#Clase Ventanafigura
class VentanaFigura:
    nombre=""
    campos=[]
    clase_figura=None

    def __init__(self,ventana):
        self.ventana=tk.Toplevel(ventana)
        self.ventana.title(self.nombre)
        self.ventana.geometry("400x300")
        self.ventana.resizable(False,False)
        self.ventana.configure(bg="#ADD8E6")
        self.entradas=[]
        self.crear_interfaz()

    def crear_interfaz(self):
        fuente=("Arial",10)

        titulo=tk.Label(self.ventana,text=self.nombre,font=("Arial",13,"bold"),bg="#ADD8E6")
        titulo.place(x=145,y=15)

        for i,nombre_campo in enumerate(self.campos):
            etiqueta=tk.Label(self.ventana,text=nombre_campo+":",font=fuente,bg="#ADD8E6")
            etiqueta.place(x=25,y=60+i*30,width=100)

            entrada=tk.Entry(self.ventana,font=fuente)
            entrada.place(x=130,y=60+i*30,width=125,height=23)
            self.entradas.append(entrada)

        boton_calcular=tk.Button(self.ventana,text="Calcular",font=("Arial",10),bg="green",fg="white",activebackground="#006400",activeforeground="white",command=self.calcular)
        boton_calcular.place(x=130,y=60+len(self.campos)*30,width=125,height=27)

        self.resultado_volumen=tk.Label(self.ventana,text="Volumen (cm³):",font=fuente,bg="#ADD8E6",anchor="w")
        self.resultado_volumen.place(x=25,y=195,width=300)

        self.resultado_superficie=tk.Label(self.ventana,text="Superficie (cm²):",font=fuente,bg="#ADD8E6",anchor="w")
        self.resultado_superficie.place(x=25,y=230,width=300)

        self.entradas[0].focus_set()

    def calcular(self):
        valores=[]

        for i,entrada in enumerate(self.entradas):
            valor=entrada.get().strip().replace(",",".")
            if valor=="":
                messagebox.showwarning("Dato faltante","Debe ingresar "+self.campos[i].lower()+".")
                entrada.focus_set()
                return

            try:
                numero=float(valor)
            except ValueError:
                messagebox.showerror("Dato incorrecto","Ingrese un valor numerico valido.")
                entrada.focus_set()
                return

            if not math.isfinite(numero) or numero<=0:
                messagebox.showerror("Dato incorrecto","Los valores deben ser numeros positivos.")
                entrada.focus_set()
                return

            valores.append(numero)

        figura=self.clase_figura(*valores)

        self.resultado_volumen.config(text="Volumen (cm³): {:.2f}".format(figura.get_volumen()))
        self.resultado_superficie.config(text="Superficie (cm²): {:.2f}".format(figura.get_superficie()))


#Clase Ventanacilindro
class VentanaCilindro(VentanaFigura):
    nombre="Cilindro"
    campos=["Radio","Altura"]
    clase_figura=Cilindro


#Clase Ventanaesfera
class VentanaEsfera(VentanaFigura):
    nombre="Esfera"
    campos=["Radio"]
    clase_figura=Esfera


#Clase Ventanapiramide
class VentanaPiramide(VentanaFigura):
    nombre="Piramide"
    campos=["Base","Altura","Apotema"]
    clase_figura=Piramide


#Clase Ventanacubo
class VentanaCubo(VentanaFigura):
    nombre="Cubo"
    campos=["Lado"]
    clase_figura=Cubo


#Clase Ventanaprisma
class VentanaPrisma(VentanaFigura):
    nombre="Prisma rectangular"
    campos=["Largo","Ancho","Altura"]
    clase_figura=Prisma


#Clase Ventanaprincipal
class VentanaPrincipal:
    def __init__(self,ventana):
        self.ventana=ventana
        self.ventana.title("Figuras geometricas")
        self.ventana.geometry("350x300")
        self.ventana.resizable(False,False)
        self.ventana.configure(bg="#ADD8E6")
        self.ventanas=[]
        self.crear_interfaz()

    def crear_interfaz(self):
        titulo=tk.Label(self.ventana,text="Figuras geometricas",font=("Arial",14,"bold"),bg="#ADD8E6")
        titulo.place(x=75,y=20)

        subtitulo=tk.Label(self.ventana,text="Seleccione una figura:",font=("Arial",10),bg="#ADD8E6")
        subtitulo.place(x=25,y=65)

        figuras=[
            ("Cilindro",VentanaCilindro),
            ("Esfera",VentanaEsfera),
            ("Piramide",VentanaPiramide),
            ("Cubo",VentanaCubo),
            ("Prisma",VentanaPrisma)
        ]

        for i,(nombre,clase_ventana) in enumerate(figuras):
            boton=tk.Button(self.ventana,text=nombre,font=("Arial",10),bg="green",fg="white",activebackground="#006400",activeforeground="white",command=lambda clase=clase_ventana:self.abrir_ventana(clase))
            boton.place(x=105,y=95+i*35,width=140,height=28)

    def abrir_ventana(self,clase_ventana):
        ventana=clase_ventana(self.ventana)
        self.ventanas.append(ventana)


def principal():
    ventana=tk.Tk()
    aplicacion=VentanaPrincipal(ventana)
    ventana.mainloop()


principal()
