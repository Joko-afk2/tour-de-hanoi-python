import tkinter as tk


# fenetre -------------------------

fenetre = tk.Tk()
fenetre.title("Tour de Hanoi - 4 disques")
fenetre.geometry("800x500")

canvas = tk.Canvas(fenetre, width=800, height=500)
canvas.pack()


# initialisation des tours
# -------------------------

tours = {
    "A": [4, 3, 2, 1],
    "B": [],
    "C": []
}

positions = {
    "A": 200,
    "B": 400,
    "C": 600
}


# Dessiner les tours
# -------------------------

for x in positions.values():
    canvas.create_rectangle(
        x - 5, 150,
        x + 5, 400,
        fill="black"
    )


# afficher les disques
# -------------------------

def afficher_disques():

    canvas.delete("disque")

    for nom_tour, disques in tours.items():

        x = positions[nom_tour]

        for i, disque in enumerate(disques):

            largeur = disque * 30
            y = 380 - i * 40

            canvas.create_rectangle(
                x - largeur,
                y - 20,
                x + largeur,
                y + 20,
                fill="blue",
                tags="disque"
            )


# Déplacer un disque
# -------------------------

def deplacer(depart, arrivee):

    disque = tours[depart].pop()

    tours[arrivee].append(disque)

    afficher_disques()

    fenetre.update()

    fenetre.after(500)


# coeur du programme de Hanoi
# -------------------------

def hanoi(n, depart, arrivee, intermediaire):

    if n == 1:

        deplacer(depart, arrivee)

    else:

        hanoi(
            n - 1,
            depart,
            intermediaire,
            arrivee
        )

        deplacer(depart, arrivee)

        hanoi(
            n - 1,
            intermediaire,
            arrivee,
            depart
        )


afficher_disques()


# ouvrir la fenetre 
# -------------------------

fenetre.after(
    1000,
    lambda: hanoi(4, "A", "C", "B")
)

fenetre.mainloop()