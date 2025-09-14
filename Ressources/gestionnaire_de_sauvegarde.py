from .crypter_de_mdp import Crypte

class Gestionnaire_de_sauvegarde():
    def __init__(self, fichier, fichier_cle):
        self.crypte = Crypte(fichier_cle)

        self.fichier = fichier

        with open(self.fichier, "a") as f:
            f.close()

    def charger_mdp(self):
        with open(self.fichier, "r") as f:
            lignes = f.readlines()
        
        resultat = []

        for i in range(0, len(lignes), 2):
            site_enregistrer = lignes[i].strip()
            id_mdp = [e.strip() for e in lignes[i+1].split("|")]

            resultat.append([site_enregistrer, id_mdp[0], self.crypte.decrypte(id_mdp[1])])

        return resultat

    def sauvegarder_mdp(self, site, identifiant, mot_de_passe):
        with open(self.fichier, "a") as f:
            f.write(f"{site}\n")

            mdp_crypte = self.crypte.crypte(mot_de_passe)

            f.write(f"{identifiant}|{mdp_crypte}\n")

    def supprimer_mdp(self, site):
        with open(self.fichier, "r") as f:
            lignes = f.readlines()

        with open(self.fichier, "w") as f:
            for i in range(0, len(lignes), 2):
                site_enregistrer = lignes[i].strip()

                if site_enregistrer != site:
                    f.write(lignes[i])
                    f.write(lignes[i+1])