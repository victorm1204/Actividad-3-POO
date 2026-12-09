
import tkinter as tk
from tkinter import messagebox
import math


#Clase Notas
class Notas:
    def __init__(self,lista_notas):
        self.lista_notas=lista_notas

    def calcular_promedio(self):
        return sum(self.lista_notas)/len(self.lista_notas)

    def calcular_desviacion(self):
        promedio=self.calcular_promedio()
        suma=0
        for nota in self.lista_notas:
            suma+=(nota-promedio)**2
        return math.sqrt(suma/len(self.lista_notas))

    def calcular_mayor(self):
        return max(self.lista_notas)

    def calcular_menor(self):
        return min(self.lista_notas)


#Clase Ventana principal
class VentanaPrincipal:
    def __init__(self,ventana):
        self.ventana=ventana
        self.ventana.title("Registro de Notas")
        self.ventana.geometry("460x390")
        self.ventana.resizable(False,False)
        self.ventana.configure(bg="#ADD8E6")
        self.campos_notas=[]
        self.crear_interfaz()

    def crear_interfaz(self):
        fuente=("Arial",10)

        titulo=tk.Label(self.ventana,text="Registro de notas",font=("Arial",13,"bold"),bg="#ADD8E6")
        titulo.place(x=155,y=10)

        for i in range(5):
            etiqueta=tk.Label(self.ventana,text="Nota {}:".format(i+1),font=fuente,bg="#ADD8E6")
            etiqueta.place(x=25,y=48+i*30,width=90)

            campo=tk.Entry(self.ventana,font=fuente,width=18)
            campo.place(x=125,y=48+i*30,width=125,height=23)
            self.campos_notas.append(campo)

        boton_calcular=tk.Button(self.ventana,text="Calcular",font=("Arial",10),bg="green",fg="white",activebackground="#006400",activeforeground="white",width=12,command=self.calcular)
        boton_calcular.place(x=110,y=205,width=120,height=27)

        boton_borrar=tk.Button(self.ventana,text="Borrar",font=("Arial",10),bg="green",fg="white",activebackground="#006400",activeforeground="white",width=12,command=self.borrar)
        boton_borrar.place(x=245,y=205,width=100,height=27)

        self.resultado_promedio=tk.Label(self.ventana,text="Promedio:",font=fuente,bg="#ADD8E6",anchor="w")
        self.resultado_promedio.place(x=25,y=250,width=350)

        self.resultado_desviacion=tk.Label(self.ventana,text="Desviación estándar:",font=fuente,bg="#ADD8E6",anchor="w")
        self.resultado_desviacion.place(x=25,y=278,width=350)

        self.resultado_mayor=tk.Label(self.ventana,text="Nota mayor:",font=fuente,bg="#ADD8E6",anchor="w")
        self.resultado_mayor.place(x=25,y=306,width=350)

        self.resultado_menor=tk.Label(self.ventana,text="Nota menor:",font=fuente,bg="#ADD8E6",anchor="w")
        self.resultado_menor.place(x=25,y=334,width=350)

        self.campos_notas[0].focus_set()

    def calcular(self):
        lista_notas=[]

        for i,campo in enumerate(self.campos_notas):
            valor=campo.get().strip()

            if valor=="":
                messagebox.showwarning("Dato faltante","Debe ingresar la nota {}.".format(i+1))
                campo.focus_set()
                return

            valor=valor.replace(",",".")
            try:
                nota=float(valor)
            except ValueError:
                messagebox.showerror("Dato incorrecto","La nota {} debe ser un número.".format(i+1))
                campo.focus_set()
                return

            if not math.isfinite(nota):
                messagebox.showerror("Dato incorrecto","Ingrese un número válido en la nota {}.".format(i+1))
                campo.focus_set()
                return

            lista_notas.append(nota)

        notas=Notas(lista_notas)
        promedio=notas.calcular_promedio()
        desviacion=notas.calcular_desviacion()
        mayor=notas.calcular_mayor()
        menor=notas.calcular_menor()

        self.resultado_promedio.config(text="Promedio: {:.2f}".format(promedio))
        self.resultado_desviacion.config(text="Desviación estándar: {:.2f}".format(desviacion))
        self.resultado_mayor.config(text="Nota mayor: {:.2f}".format(mayor))
        self.resultado_menor.config(text="Nota menor: {:.2f}".format(menor))

    def borrar(self):
        for campo in self.campos_notas:
            campo.delete(0,tk.END)

        self.resultado_promedio.config(text="Promedio:")
        self.resultado_desviacion.config(text="Desviación estándar:")
        self.resultado_mayor.config(text="Nota mayor:")
        self.resultado_menor.config(text="Nota menor:")
        self.campos_notas[0].focus_set()


def principal():
    ventana=tk.Tk()
    aplicacion=VentanaPrincipal(ventana)
    ventana.mainloop()


if __name__=="__main__":
    principal()
