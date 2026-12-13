jugadorA=""
jugadorB=""
ganador=""
ja=""
jb=""
import random
import tkinter as tk

def Jugador1 ():
    seleccion1= random.randint(1,3)
    return seleccion1
def Dibujo():
    pedir_con_botones("Jugador 2")
def pedir_con_botones(titulo_jugador):
  eleccion = 0  # Aquí se guardará 1, 2 o 3

  def elegir(numero):
        nonlocal eleccion
        eleccion = numero
        global b
        b=eleccion
        ventana.destroy()  
  ventana = tk.Tk()
  ventana.title(titulo_jugador)
  ventana.geometry("320x150")
  tk.Label(ventana, text=f"{titulo_jugador}: Elige una opción", font=("Arial", 11)).pack(pady=15)
  marco = tk.Frame(ventana)
  marco.pack(pady=5)
  tk.Button(marco, text="Piedra", width=10, command=lambda: elegir(1)).pack(side=tk.LEFT, padx=5)
  tk.Button(marco, text="Papel", width=10, command=lambda: elegir(2)).pack(side=tk.LEFT, padx=5)
  tk.Button(marco, text="Tijera", width=10, command=lambda: elegir(3)).pack(side=tk.LEFT, padx=5)

  ventana.mainloop()
def Juego(seleccion1,seleccion2):
    ja=""
    jb=""
    if (seleccion1==1):
        ja="piedra"
    if (seleccion1==2):
        ja="papel"
    if (seleccion1==3):
        ja="tijera"
    if (seleccion2==1):
        jb="piedra"
    if (seleccion2==2):
       jb="papel"
    if (seleccion2==3):
        jb="tijera"
    global jugadorA
    jugadorA=ja
    global jugadorB
    jugadorB=jb
def Resultados (jugadorA,jugadorB):
    if (jugadorA=="piedra"and jugadorB=="piedra"):
            ganador="Empate"
    if (jugadorA=="piedra"and jugadorB=="papel"):
            ganador="Ganaste"
    if (jugadorA=="piedra"and jugadorB=="tijera"):
            ganador="Perdiste"
    if (jugadorA=="papel"and jugadorB=="piedra"):
            ganador="Perdiste"
    if (jugadorA=="papel"and jugadorB=="papel"):
            ganador="Empate"
    if (jugadorA=="papel"and jugadorB=="tijera"):
            ganador="Ganaste"
    if (jugadorA=="tijera"and jugadorB=="piedra"):
            ganador="Ganaste"
    if (jugadorA=="tijera"and jugadorB=="papel"):
            ganador="Perdiste"
    if (jugadorA=="tijera"and jugadorB=="tijera"):
            ganador="Empate"
    return ganador
def Imprimir_Ganador(ganador):
    global jugadorA
    global jugadorB
    ventana = tk.Tk()
    ventana.title("Resultado")
    ventana.geometry("320x150")
    tk.Label(ventana, text=f"{ganador} tu:{jugadorB} Pc:{jugadorA}", font=("Arial", 11)).pack(pady=15)
    marco = tk.Frame(ventana)
    marco.pack(pady=5)
    ventana.mainloop()

a=Jugador1()
Dibujo()
Juego(a,b)
Imprimir_Ganador(Resultados(jugadorA,jugadorB))
   