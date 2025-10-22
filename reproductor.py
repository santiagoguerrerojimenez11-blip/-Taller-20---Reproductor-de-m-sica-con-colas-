from collections import deque
import os, time

cola = deque()

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

def marco(titulo):
    ancho = 58
    print("┏" + "━"*ancho + "┓")
    print("┃" + titulo.center(ancho) + "┃")
    print("┣" + "━"*ancho + "┫")

def pie():
    print("┗" + "━"*58 + "┛")

def pausa():
    input("\n↩ Enter para continuar...")

def agregar():
    nombre = input("\n♫ Nombre de la canción: ").strip()
    if nombre:
        cola.append(nombre)
        print("\n✔ cancion agregada")
    else:
        print("\n✖ nombre vacío")

def reproducir():
    if cola:
        print(f"\n▶ reproduciendo: {cola.popleft()}")
    else:
        print("\n✖ no hay canciones")

def mostrar():
    if cola:
        print("\n⏱ en espera:")
        for i, c in enumerate(cola, 1):
            print(f"   {i:>2}. {c}")
    else:
        print("\n✖ vacia")

def ver_siguiente():
    if cola:
        print(f"\n➡ siguiente: {cola[0]}")
    else:
        print("\n✖ no hay siguiente")

while True:
    limpiar()
    marco(" REPRODUCTOR Santiago Music ")
    print("┃  1) Agregar canción a la cola                 ┃")
    print("┃  2) Reproducir (eliminar) primera canción     ┃")
    print("┃  3) Mostrar canciones en espera               ┃")
    print("┃  4) Ver siguiente canción                     ┃")
    print("┃  5) Salir                                     ┃")
    pie()
    op = input("Opción: ").strip()
    if op == "1":
        agregar(); pausa()
    elif op == "2":
        reproducir(); pausa()
    elif op == "3":
        mostrar(); pausa()
    elif op == "4":
        ver_siguiente(); pausa()
    elif op == "5":
        print("\nHasta pronto!"); time.sleep(0.6); break
    else:
        print("\nOpción inválida"); time.sleep(0.7)
