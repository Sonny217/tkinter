import tkinter as tk

class Aplicacion:
    def __init__(self):
        self.valor=1
        self.ventana1=tk.Tk()
        self.ventana1.title("Suma de valores")
        self.ventana1.geometry("500x500")
    
        self.dato1=tk.IntVar()
        self.dato2=tk.IntVar()

        self.label1=tk.Label(self.ventana1, text="Valor 1")
        self.label1.grid(row=0, column=0)
        self.label2=tk.Label(self.ventana1, text="Valor 2")
        self.label2.grid(row=1, column=0)
        self.entry1=tk.Entry(self.ventana1, width=10, textvariable=self.dato1)
        self.entry1.grid(row=0, column=1)
        self.entry1=tk.Entry(self.ventana1, width=10, textvariable=self.dato2)
        self.entry1.grid(row=1, column=1)
        self.label3=tk.Label(self.ventana1, text="Resultado")
        self.label3.grid(row=3, column=0)

        self.boton1=tk.Button(self.ventana1, text="Sumar", command=self.sumar)
        self.boton1.grid(row=2, column=0)
        self.ventana1.mainloop()
        
    def sumar(self):
        sum=self.dato1.get()+self.dato2.get()
        self.label3.config(text=f"Resultado: {sum}")

        

aplicacion1=Aplicacion()