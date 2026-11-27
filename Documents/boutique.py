import os
from datetime import datetime

FICHIER_STOCK = "stock.txt"
FICHIER_COMMANDES = "commandes.txt"
DOSSIER_FACTURES = "factures"

STOCK_INITIAL = [
    ("Ordinateur portable", 350000, 10),
    ("Smartphone", 120000, 15),
    ("Casque audio", 15000, 25),
    ("Clavier", 8000, 30),
    ("Souris", 5000, 40),
    ("Clé USB 64Go", 6500, 50),
]


def creer_stock_initial():
    with open(FICHIER_STOCK, "w", encoding="utf-8") as f:
        for nom, prix, qte in STOCK_INITIAL:
            f.write(f"{nom};{prix};{qte}\n")


def charger_stock():
    """Lit stock.txt et renvoie une liste de dictionnaires."""
    if not os.path.exists(FICHIER_STOCK):
        creer_stock_initial()

    stock = []
    try:
        with open(FICHIER_STOCK, "r", encoding="utf-8") as f:
            for num_ligne, ligne in enumerate(f, start=1):
                ligne = ligne.strip()
                if not ligne:
                    continue
                try:
                    nom, prix, qte = ligne.split(";")
                    stock.append({"nom": nom.strip(), "prix": int(prix), "qte": int(qte)})
                except ValueError:
                    print(f"[Avertissement] Ligne {num_ligne} de {FICHIER_STOCK} ignorée (format invalide).")
    except OSError as e:
        print(f"Erreur de lecture du stock : {e}")
        return []
    return stock


def sauvegarder_stock(stock):
    try:
        with open(FICHIER_STOCK, "w", encoding="utf-8") as f:
            for a in stock:
                f.write(f"{a['nom']};{a['prix']};{a['qte']}\n")
        return True
    except OSError as e:
        print(f"Erreur d'écriture du stock : {e}")
        return False


def afficher_stock(stock):
    print("\n" + "=" * 62)
    print(f"{'N°':<4}{'Article':<26}{'Prix (FCFA)':>14}{'Stock':>10}")
    print("-" * 62)
    for i, a in enumerate(stock, start=1):
        print(f"{i:<4}{a['nom']:<26}{a['prix']:>14,}{a['qte']:>10}".replace(",", " "))
    print("=" * 62)

def choisir_article(stock):
    """Demande un article (numéro ou nom). Renvoie son index, ou None si invalide."""
    saisie = input("\nEntrez le numéro ou le nom de l'article : ").strip()
    if not saisie:
        print("Erreur : vous n'avez rien saisi.")
        return None

    if saisie.isdigit():
        index = int(saisie) - 1
        if 0 <= index < len(stock):
            return index
        print(f"Erreur : l'article n°{saisie} n'existe pas dans la boutique.")
        return None

    for i, a in enumerate(stock):
        if a["nom"].lower() == saisie.lower():
            return i
    print(f"Erreur : « {saisie} » ne figure pas dans la boutique.")
    return None


def choisir_quantite(article, deja_dans_panier):
    """Demande une quantité valide. Renvoie un entier, ou None si invalide."""
    disponible = article["qte"] - deja_dans_panier
    if disponible <= 0:
        print(f"Désolé, « {article['nom']} » n'est plus disponible (stock épuisé ou déjà tout dans votre panier).")
        return None

    saisie = input(f"Quantité souhaitée (disponible : {disponible}) : ").strip()
    try:
        qte = int(saisie)
    except ValueError:
        print("Erreur : la quantité doit être un nombre entier.")
        return None

    if qte <= 0:
        print("Erreur : la quantité doit être supérieure à 0.")
        return None
    if qte > disponible:
        print(f"Erreur : stock insuffisant. Il ne reste que {disponible} unité(s).")
        return None
    return qte


def oui_non(question):
    """Pose une question jusqu'à obtenir une réponse o/n valide."""
    while True:
        rep = input(question).strip().lower()
        if rep in ("o", "oui", "y", "yes"):
            return True
        if rep in ("n", "non", "no"):
            return False
        print("Réponse invalide. Tapez 'o' pour oui ou 'n' pour non.")


def construire_facture(panier, stock, nom_client, numero):
    lignes = []
    lignes.append("=" * 62)
    lignes.append(f"{'FACTURE N° ' + numero:^62}")
    lignes.append("=" * 62)
    lignes.append(f"Client : {nom_client}")
    lignes.append(f"Date   : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    lignes.append("-" * 62)
    lignes.append(f"{'Article':<24}{'Qté':>5}{'Prix unit.':>14}{'Total':>16}")
    lignes.append("-" * 62)

    total = 0
    for index, qte in panier.items():
        a = stock[index]
        sous_total = a["prix"] * qte
        total += sous_total
        lignes.append(f"{a['nom']:<24}{qte:>5}{a['prix']:>14,}{sous_total:>16,}".replace(",", " "))

    lignes.append("-" * 62)
    lignes.append(f"{'TOTAL À PAYER (FCFA)':<43}{total:>19,}".replace(",", " "))
    lignes.append("=" * 62)
    return "\n".join(lignes), total


def prochain_numero_facture():
    os.makedirs(DOSSIER_FACTURES, exist_ok=True)
    existantes = [f for f in os.listdir(DOSSIER_FACTURES) if f.startswith("facture_") and f.endswith(".txt")]
    return f"{len(existantes) + 1:04d}"


def enregistrer_facture(texte, numero):
    chemin = os.path.join(DOSSIER_FACTURES, f"facture_{numero}.txt")
    try:
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte + "\n")
        return chemin
    except OSError as e:
        print(f"Erreur lors de l'enregistrement de la facture : {e}")
        return None


def enregistrer_commande(panier, stock, nom_client, numero, total):
    details = ", ".join(f"{stock[i]['nom']} x{q}" for i, q in panier.items())
    try:
        with open(FICHIER_COMMANDES, "a", encoding="utf-8") as f:
            f.write(
                f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} | Facture {numero} | "
                f"{nom_client} | {details} | Total : {total} FCFA\n"
            )
    except OSError as e:
        print(f"Erreur lors de l'enregistrement de la commande : {e}")


def main():
    print("=" * 62)
    print(f"{'BIENVENUE DANS NOTRE BOUTIQUE !':^62}")
    print("=" * 62)

    stock = charger_stock()
    if not stock:
        print("Impossible de charger le stock. Fermeture du programme.")
        return

    nom_client = ""
    while not nom_client:
        nom_client = input("Quel est votre nom ?: ").strip()
        if not nom_client:
            print("Veuillez entrer un nom.")

    panier = {}  # index de l'article -> quantité

    while True:
        afficher_stock(stock)
        index = choisir_article(stock)
        if index is not None:
            qte = choisir_quantite(stock[index], panier.get(index, 0))
            if qte is not None:
                panier[index] = panier.get(index, 0) + qte
                print(f"✔ {qte} x {stock[index]['nom']} ajouté(s) au panier.")

        if not oui_non("\nVoulez-vous commander autre chose ? (o/n) : "):
            break

    if not panier:
        print("\nVotre panier est vide, aucune facture à établir.")
    else:
        numero = prochain_numero_facture()
        facture, total = construire_facture(panier, stock, nom_client, numero)
        print("\n" + facture)

        if oui_non("\nValidez-vous cette facture ? (o/n) : "):
            for index, qte in panier.items():
                stock[index]["qte"] -= qte

            if sauvegarder_stock(stock):
                chemin = enregistrer_facture(facture, numero)
                enregistrer_commande(panier, stock, nom_client, numero, total)
                print("\nCommande validée et stock mis à jour.")
                if chemin:
                    print(f"Facture enregistrée dans : {chemin}")
            else:
                print("\nLa commande n'a pas pu être enregistrée.")
        else:
            print("\nFacture annulée. Aucune modification du stock.")

    print("\n" + "=" * 62)
    print(f"{'Merci pour votre visite, au revoir et à bientôt !':^62}")
    print("=" * 62)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgramme interrompu. Au revoir !")