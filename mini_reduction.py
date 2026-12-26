def calculer_reduction(prix_initial, est_etudiant, fidelite):
    reduction = 0.0

    if est_etudiant:
        reduction += prix_initial * 0.10
    if fidelite >= 5:
        reduction += prix_initial * 0.15
    if prix_initial > 100:
        reduction += 5.0

    prix_final = max(0.0, prix_initial - reduction)
    return prix_initial - prix_final, prix_final


def lire_prix():
    while True:
        try:
            prix = float(input("Prix du produit (€) : "))
            if prix < 0:
                print("Le prix doit être positif ou nul.")
                continue
            return prix
        except ValueError:
            print("Saisie invalide : entrez un nombre.")


def lire_fidelite():
    while True:
        try:
            annees = int(input("Fidélité (en années) : "))
            if annees < 0:
                print("La fidélité doit être positive ou nulle.")
                continue
            return annees
        except ValueError:
            print("Saisie invalide : entrez un entier.")


def main():
    prix = lire_prix()

    reponse = input("Êtes-vous étudiant ? (o/n) : ").strip().lower()
    while reponse not in ("o", "n"):
        reponse = input("Répondez par o ou n : ").strip().lower()
    etudiant = reponse == "o"

    fidelite = lire_fidelite()
    reduction, prix_final = calculer_reduction(prix, etudiant, fidelite)

    print(f"Réduction totale : {reduction:.2f} €")
    print(f"Prix final : {prix_final:.2f} €")


if __name__ == "__main__":
    main()
