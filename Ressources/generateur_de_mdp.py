import tkinter as tk
import string
from random import choices
from .historique_de_mdp import Historique_de_mdp
from .gestionnaire_de_sauvegarde import Gestionnaire_de_sauvegarde
import winsound
from tkinter import messagebox


class Generateur_de_mdp():
    def __init__(self, root, fichier_sauvegarde, fichier_cle):
        self.root = root

        self.is_usb = True
        
        try:
            with open(fichier_cle, 'r'):
                pass
        except FileNotFoundError:
            self.is_usb = False

        self.longueur = tk.IntVar(value = 12)

        self.mdp_label = tk.Label(root, text="Votre mot de passe", font="Arial, 14")
        self.mdp_text = tk.Label(root, text="", font="Arial, 16", bg="lightgray", width=34)

        self.longueur_label = tk.Label(root, text="Longueur du mot de passe")
        self.longueur_slider = tk.Scale(root, from_=8, to=32, orient="horizontal", variable=self.longueur)

        self.frame_button = tk.Frame(root)
        self.button_generer = tk.Button(self.frame_button, text="Generer", command=self.generer_mot_de_passe)
        self.button_copier = tk.Button(self.frame_button, text="Copier", command=self.copier_mot_de_passe)

        self.frame_entree = tk.Frame(root)

        self.site_label = tk.Label(self.frame_entree, text="Site : ")
        self.site = tk.Entry(self.frame_entree, width=30)
        self.identifiant_label = tk.Label(self.frame_entree, text="Identifiant : ")
        self.identifiant = tk.Entry(self.frame_entree, width=30)
        self.mot_de_passe_label = tk.Label(self.frame_entree, text="Mot de passe : ")
        self.mot_de_passe = tk.Entry(self.frame_entree, width=30)

        self.frame_button_info = tk.Frame(root)
        self.button_sauvegarde = tk.Button(self.frame_button_info, text="Sauvegarder", command=self.sauvegarder_mot_de_passe)
        self.button_historique = tk.Button(self.frame_button_info, text="Historique de mot de passe", command=self.afficher_historique)

        self.root.title("generateur de mot de passe")
        self.root.geometry("420x420")

        self.mdp_label.pack(pady=10)
        self.mdp_text.pack(pady=10)

        self.longueur_label.pack(pady=5)
        self.longueur_slider.pack(pady=5)

        self.frame_button.pack(pady=10)
        self.button_generer.pack(side=tk.LEFT, padx=5)
        self.button_copier.pack(side=tk.LEFT, padx=5)

        self.frame_entree.pack(pady=10)

        self.site_label.grid(row=0, column=0, pady=5)
        self.site.grid(row=0, column=1, pady=5)
        self.identifiant_label.grid(row=1, column=0, pady=5)
        self.identifiant.grid(row=1, column=1, pady=5)
        self.mot_de_passe_label.grid(row=2, column=0, pady=5)
        self.mot_de_passe.grid(row=2, column=1, pady=5)

        self.frame_button_info.pack(pady=10)
        self.button_sauvegarde.pack(side=tk.LEFT, pady=5)
        self.button_historique.pack(side=tk.LEFT, pady=5)

        self.save = Gestionnaire_de_sauvegarde(fichier_sauvegarde, fichier_cle)

    def generer_mot_de_passe(self):
        longueur = self.longueur.get()
        mot_de_passe = "".join(choices(string.ascii_letters + string.digits + string.punctuation, k=longueur))

        self.mdp_text.config(text=mot_de_passe)

    def copier_mot_de_passe(self):
        mdp_entree = self.mdp_text.cget("text")

        self.root.clipboard_clear()
        self.root.clipboard_append(mdp_entree)
        self.root.update()

        self.mot_de_passe.delete(0, tk.END)
        self.mot_de_passe.insert(0, mdp_entree)
    
    def afficher_historique(self):
        self.signaler_pas_cle()

        historique = tk.Toplevel(self.root)
        hist_de_mdp = Historique_de_mdp(historique, self.save)
        
        self.root.mainloop()
    
    def sauvegarder_mot_de_passe(self):
        self.signaler_pas_cle()
        
        site = self.site.get().strip()
        identifiant = self.identifiant.get().strip()
        mot_de_passe = self.mot_de_passe.get().strip()
        
        site_decoup = site.split(".")

        if (site and identifiant and mot_de_passe) and (len(site_decoup) == 3) and (site_decoup[0] == "www" and site_decoup[2] in ["com", "org", "fr"]):
            self.save.sauvegarder_mdp(site, identifiant, mot_de_passe)

            self.site.delete(0, tk.END)
            self.identifiant.delete(0, tk.END)
            self.mot_de_passe.delete(0, tk.END)
        else:
            winsound.MessageBeep(winsound.MB_ICONHAND)

    def signaler_pas_cle(self):
        if self.is_usb == False:
            result = messagebox.askyesno("Clé manquante", 
            "Insérez une clé et redémarrez l'application.\nVoulez-vous continuer avec la clé par défaut ?")
            
            if not result:
                self.root.destroy()