import tkinter as tk
from Ressources.generateur_de_mdp import Generateur_de_mdp

root = tk.Tk()
generateur_de_mdp = Generateur_de_mdp(root, 
                                      fichier_sauvegarde="Ressources/mdp/mdp.txt", 
                                      fichier_cle="E:/cle.key")

root.mainloop()