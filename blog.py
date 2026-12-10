# 4. Écrivez un petit client en ligne de commande blog.py qui accepte ces commandes : 
#○ python blog.py lire 5 
#○ python blog.py creer "Titre" "Contenu" 
#○ python blog.py modifier 5 "Nouveau titre" 
#○ python blog.py supprimer 5


import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

headers = {
    "Content-Type": "application/json; charset=UTF-8"
}

menu = True

while menu:

    print("\n===== CLIENT BLOG =====")
    print("1 - Lire un article")
    print("2 - Créer un article")
    print("3 - Modifier un article")
    print("4 - Supprimer un article")
    print("5 - Quitter")

    choix = input("Choisissez une commande : ")

    # LIRE UN ARTICLE
    if choix == "1":
        post_id = input("Entrez l'identifiant de l'article : ")

        reponse = requests.get(
            f"{BASE_URL}/posts/{post_id}",
            headers=headers
        )

        print("Code :", reponse.status_code)
        print(reponse.json())

    # CRÉER UN ARTICLE
    elif choix == "2":
        titre = input("Entrez le titre : ")
        contenu = input("Entrez le contenu : ")

        nouvel_article = {
            "title": titre,
            "body": contenu,
            "userId": 1
        }

        reponse = requests.post(
            f"{BASE_URL}/posts",
            json=nouvel_article,
            headers=headers
        )

        print("Code :", reponse.status_code)
        print(reponse.json())

    # MODIFIER UN ARTICLE
    elif choix == "3":
        post_id = input("Entrez l'identifiant de l'article : ")
        nouveau_titre = input("Entrez le nouveau titre : ")

        modification = {
            "title": nouveau_titre
        }

        reponse = requests.patch(
            f"{BASE_URL}/posts/{post_id}",
            json=modification,
            headers=headers
        )

        print("Code :", reponse.status_code)
        print(reponse.json())

    # SUPPRIMER UN ARTICLE
    elif choix == "4":
        post_id = input("Entrez l'identifiant de l'article : ")

        reponse = requests.delete(
            f"{BASE_URL}/posts/{post_id}",
            headers=headers
        )

        print("Code :", reponse.status_code)
        print("Réponse :", reponse.text)

    # QUITTER LE MENU
    elif choix == "5":
        menu = False
        print("Fermeture du programme. À bientôt !")

    else:
        print("Choix invalide. Veuillez choisir entre 1 et 5.")




headers = {"Content-Type": "application/json; charset=UTF-8"}

print("En-têtes envoyés :")
print(reponse.request.headers)

print("Content-Type envoyé :",
      reponse.request.headers.get("Content-Type"))