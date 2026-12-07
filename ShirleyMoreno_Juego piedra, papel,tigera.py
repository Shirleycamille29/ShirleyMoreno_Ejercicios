jugadorA=""
jugadorB=""
ganador=""
def Jugador1 ():
    import random
    seleccion1= random.randint(1,3)
    return seleccion1
def Dibujo():
    #Este bloque tendra a futuro el dibujo de los botones de piedra papel o tijera, por ahora se imprimira para que selecciones
    seleccion2=int(input ("Selecione 1 para piedra, 2 para papel, 3 para tijera"))
    return seleccion2
def Juego(seleccion1,seleccion2):
    ja=""
    jb=""
    if (seleccion1==1):
        ja="piedra"
    if (seleccion1==2):
        ja="papel"
    if (seleccion1==3):
        ja="tigera"
    if (seleccion2==1):
        jb="piedra"
    if (seleccion2==2):
       jb="papel"
    if (seleccion2==3):
        jb="tigera"
    global jugadorA
    jugadorA=ja
    global jugadorB
    jugadorB=jb
def Resultados (jugadorA,jugadorB):
    if (jugadorA=="piedra"and jugadorB=="piedra"):
            ganador="Empate"
    if (jugadorA=="piedra"and jugadorB=="papel"):
            ganador="Ganaste"
    if (jugadorA=="piedra"and jugadorB=="tigera"):
            ganador="Perdiste"
    if (jugadorA=="papel"and jugadorB=="piedra"):
            ganador="Perdiste"
    if (jugadorA=="papel"and jugadorB=="papel"):
            ganador="Empate"
    if (jugadorA=="papel"and jugadorB=="tigera"):
            ganador="Ganaste"
    if (jugadorA=="tigera"and jugadorB=="piedra"):
            ganador="Ganaste"
    if (jugadorA=="tigera"and jugadorB=="papel"):
            ganador="Perdiste"
    if (jugadorA=="tigera"and jugadorB=="tigera"):
            ganador="Empate"
    return ganador
while True :
    a=Jugador1()
    b=Dibujo()
    Juego(a,b)
    print(Resultados(jugadorA,jugadorB))
