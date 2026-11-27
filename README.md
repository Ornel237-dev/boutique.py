# boutique.py

Boutique Python

Programme Python en ligne de commande qui simule une boutique : l'utilisateur consulte les articles, passe une commande, reçoit une facture détaillée et, s'il la valide, le stock est mis à jour.

Projet réalisé dans le cadre d'un devoir de programmation Python.

Fonctionnalités

	•	Message de bienvenue au lancement
	•	Stock géré dans un fichier texte (stock.txt) avec au moins 5 articles (nom, prix, quantité)
	•	Commande d'un ou plusieurs articles (choix par numéro ou par nom, puis quantité)
	•	Question « Voulez-vous commander autre chose ? » après chaque commande
	•	Facture détaillée (articles, quantités, prix unitaires, total) affichée à l'écran
	•	Validation de la facture : mise à jour du stock et enregistrement de la commande
	•	Facture enregistrée dans un fichier texte (dossier factures/)
	•	Message d'au revoir

Gestion des erreurs

Le programme gère les saisies invalides :

	•	article inexistant ou numéro hors de la liste
	•	saisie vide
	•	quantité non numérique, négative ou nulle
	•	quantité supérieure au stock disponible
	•	réponse autre que o / n aux questions
	•	lignes mal formées ou fichier illisible dans stock.txt
	•	interruption du programme (Ctrl+C)

Prérequis

	•	Python 3.6 ou plus récent
	•	Aucune bibliothèque externe (uniquement les modules standard os et datetime)

Lancement

python boutique.py

Selon l'installation, utiliser python3 boutique.py ou py boutique.py.

Fichiers

Fichier	Rôle
boutique.py	Script principal
stock.txt	Base de données du stock, format nom;prix;quantite (créé automatiquement au premier lancement)
factures/facture_XXXX.txt	Une facture par commande validée
commandes.txt	Historique des commandes validées

Exemple de facture

==============================================================
                       FACTURE N° 0001
==============================================================
Client : Jean
Date   : 27/11/2026 11:12:34
--------------------------------------------------------------
Article                   Qté    Prix unit.           Total
--------------------------------------------------------------
Ordinateur portable         2       350 000         700 000
Souris                      3         5 000          15 000
--------------------------------------------------------------
TOTAL À PAYER (FCFA)                                   715 000
==============================================================

Auteur

Mbialeu Tiako Brayan Ornel : GitHub