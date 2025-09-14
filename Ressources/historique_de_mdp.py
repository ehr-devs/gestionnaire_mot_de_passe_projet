import tkinter as tk
import winsound

class Historique_de_mdp():
    def __init__(self, root, save):
        self.save = save

        self.is_first_time = True

        self.root = root
        self.longueur = tk.IntVar(value = 12)

        self.historique_label = tk.Label(root, text="Votre historique", font="Arial, 14")
        self.historique_list = tk.Listbox(root, font="Arial, 16", bg="lightgray")

        self.root.title("generateur de mot de passe")

        self.historique_label.pack(pady=10)
        self.historique_list.pack(pady=10, fill=tk.BOTH)

        self.charger_historique()

    def charger_historique(self):
        self.historique_list.delete(0, tk.END)

        mdp = self.save.charger_mdp()
        maximum = 20

        for e in mdp:
            result = f"{e[0]} {e[1]} {e[2]}"

            maximum = len(result) if maximum < len(result) else maximum

            self.historique_list.insert(tk.END, result)

        self.historique_list.config(width=maximum)

        self.root.bind("<Delete>", self.supprimer_mdp)

    def supprimer_mdp(self, event=None):
        try:
            selection_actuelle = self.historique_list.curselection()[0]
            contenu = self.historique_list.get(selection_actuelle)
            site = contenu.split(" ")[0]

            self.historique_list.delete(selection_actuelle)
            self.save.supprimer_mdp(site)
        except IndexError:
            winsound.MessageBeep(winsound.MB_ICONHAND)