import json
import csv
from datetime import datetime
from io import StringIO
from xml.etree.ElementTree import Element, tostring


# MIXINS

class Horodatable:
    """Ajoute un timestamp automatique quand on enregistre un etat."""
    def horodatage(self):
        return datetime.now()


class Journalisable:
    """Permet d'afficher des logs."""
    def journaliser(self, message: str):
        print(f"[Journal] {datetime.now()}: {message}")


class Historisable(Horodatable):
    """Garde un historique des etats successifs de l'objet."""
    def __init__(self, *args, **kwargs):
        self.historique = []
        super().__init__(*args, **kwargs)

    def enregistrer_etat(self, action: str = ""):
        etat = self.__dict__.copy()
        self.historique.append({
            "date": self.horodatage(),
            "action": action,
            "etat": etat
        })


class Serializable:
    def to_json(self):
        def convert(o):
            if isinstance(o, datetime):
                return o.isoformat()
            raise TypeError(f"{type(o).__name__} not serializable")

        return json.dumps(self.__dict__, ensure_ascii=False, default=convert)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))



class ExportCSV:
    """Export de l'objet en CSV (une seule ligne)."""
    def to_csv(self):
        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=self.__dict__.keys())
        writer.writeheader()
        writer.writerow(self.__dict__)
        return output.getvalue()


class ExportXML:
    """Export de l'objet en XML."""
    def to_xml(self, root_name="objet"):
        root = Element(root_name)
        for k, v in self.__dict__.items():
            child = Element(k)
            child.text = str(v)
            root.append(child)
        return tostring(root, encoding="unicode")


#CLASSES METIER

class Contrat(Serializable, Historisable, Journalisable, ExportCSV, ExportXML):
    def __init__(self, id: int, description: str):
        super().__init__()  # initialise Historisable
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc: str):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat(action="avant modification")
        self.description = nouvelle_desc
        self.enregistrer_etat(action="apres modification")


class Commande(Serializable, Historisable, Journalisable, ExportCSV, ExportXML):
    def __init__(self, numero: int, produit: str, quantite: int):
        super().__init__()
        self.numero = numero
        self.produit = produit
        self.quantite = quantite

    def changer_quantite(self, qte: int):
        self.journaliser(f"Changement quantite commande {self.numero}")
        self.enregistrer_etat(action="avant changement quantite")
        self.quantite = qte
        self.enregistrer_etat(action="apres changement quantite")


class Client(Serializable, Historisable, Journalisable, ExportCSV, ExportXML):
    def __init__(self, id: int, nom: str, email: str):
        super().__init__()
        self.id = id
        self.nom = nom
        self.email = email

    def modifier_email(self, nouvel_email: str):
        self.journaliser(f"Modification email client {self.id}")
        self.enregistrer_etat(action="avant modification email")
        self.email = nouvel_email
        self.enregistrer_etat(action="apres modification email")


#EXEMPLES 

if __name__ == "__main__":
    #Contrat
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())

    print("\nHistorique contrat :")
    for h in c.historique:
        print(h)

    print("\nCSV contrat :")
    print(c.to_csv())

    print("XML contrat :")
    print(c.to_xml("contrat"))


    #Commande
    cmd = Commande(100, "PC portable", 2)
    cmd.changer_quantite(5)

    print("\nJSON commande :")
    print(cmd.to_json())

    print("XML commande :")
    print(cmd.to_xml("commande"))


    #Client
    cl = Client(7, "Soukaina", "test@gmail.com")
    cl.modifier_email("new@gmail.com")

    print("\nCSV client :")
    print(cl.to_csv())
