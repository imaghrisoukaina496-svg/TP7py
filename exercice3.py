from datetime import datetime
import copy


# MIXINS

class ValidationMixin:
    """Vérifie que le titre est toujours valide."""
    def valider_titre(self):
        if not getattr(self, "titre", None) or not str(self.titre).strip():
            raise ValueError("Le titre est obligatoire et ne doit pas être vide.")


class HistoriqueMixin:
    """Enregistre l'historique des descriptions."""
    def __init__(self, *args, **kwargs):
        self._historique_descriptions = []
        super().__init__(*args, **kwargs)

    def enregistrer_description(self):
        # Clone de la description actuelle avant modification
        ancienne = copy.deepcopy(getattr(self, "description", None))
        self._historique_descriptions.append({
            "date": datetime.now(),
            "description": ancienne
        })

    def afficher_historique(self):
        if not self._historique_descriptions:
            print("Aucun historique.")
            return

        print("=== Historique des descriptions ===")
        for i, h in enumerate(self._historique_descriptions, start=1):
            print(f"{i}. [{h['date']}] {h['description']}")


class JournalisationMixin:
    """Journalise les actions dans la console."""
    def journaliser(self, action: str):
        print(f"[Journal] {datetime.now()}: {action}")


# CLASSE METIER

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str):
        super().__init__() 
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        self.valider_titre()
        self.journaliser(f"Creation de la tache '{self.titre}'")

    def mettre_a_jour(self, nouvelle_description: str):
        self.valider_titre()

        self.enregistrer_description()

        self.description = nouvelle_description
        self.journaliser(f"Mise a jour de la tache '{self.titre}'")


#EXEMPLE D’UTILISATION

if __name__ == "__main__":
    t = Tache("Preparer reunion", "Faire l'ordre du jour")

    t.mettre_a_jour("Faire l'ordre du jour + envoyer invitations")
    t.mettre_a_jour("Ajouter les points budget et planning")

    print("\nDescription actuelle :", t.description)
    print("Date creation :", t.date_creation)

    print()
    t.afficher_historique()
