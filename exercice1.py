from datetime import datetime
import json
from abc import ABC, abstractmethod

class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action a {datetime.now()}")


class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")


class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)


class Historisable:
    def __init__(self, *args, **kwargs):
        self._historique = []
        super().__init__(*args, **kwargs)

    def ajouter_action(self, action: str):
        self._historique.append(action)

    def historique(self):
        return list(self._historique)


# -------- ABC (contrat) --------

class Sauvegardable(ABC):
    @abstractmethod
    def sauvegarder(self):
        pass


class Document(Horodatable, Validable, Serializable, Historisable, Sauvegardable):
    def __init__(self, titre, contenu):
        super().__init__()  # nécessaire pour Historisable
        self.titre = titre
        self.contenu = contenu

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.ajouter_action("sauvegarde")
        print(f"Document '{self.titre}' sauvegarde.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()

    print("\nJSON du document :")
    print(doc.to_json())

    print("\nHistorique :")
    print(doc.historique())
