import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

headers = {"Content-Type": "application/json; charset=UTF-8"}


# 1. Créez un article avec POST. Affichez le code de retour et l'id attribué par le serveur. 
# Quel code obtenez-vous et pourquoi n'est-ce pas 200 ?


nouvel_article = {"title": "Mon titre",
                  "body": "Mon contenu",
                  "userId": 1}

reponse = requests.post(
    f"{BASE_URL}/posts",
    json=nouvel_article,
    headers=headers)

print("Code retour :", reponse.status_code)

article = reponse.json()
print("ID attribué :", article["id"])
print("Réponse :", article)


print('\n' , '-' * 50  , '\n')


# 2. Remplacez entièrement l'article n°1 avec PUT, puis modifiez seulement son titre avec 
# PATCH. Comparez les deux réponses : quels champs disparaissent avec PUT si 
# vous n'envoyez que le titre ? 

# avec PUT

article_modifie = {"title": "Nouveau titre complet",
                   "body": "Nouveau contenu",
                   "userId": 1}

reponse = requests.put(f"{BASE_URL}/posts/1",
                       json=article_modifie,
                       headers=headers)

print("Code retour PUT :", reponse.status_code)
print("Réponse PUT :", reponse.json())


print('\n' , '-' * 50  , '\n')


# avec PATCH

modification = {"title": "Titre modifié avec PATCH"}

reponse = requests.patch(f"{BASE_URL}/posts/1",
                         json=modification,
                         headers=headers)

print("Code retour PATCH :", reponse.status_code)
print("Réponse PATCH :", reponse.json())


print('\n' , '-' * 50  , '\n')



# 3. Supprimez l'article n°1 avec DELETE et 
#  affichez le code de retour et le corps de la réponse. 


reponse = requests.delete(f"{BASE_URL}/posts/1",headers=headers)

print("Code retour DELETE :", reponse.status_code)
print("Corps de la réponse :", reponse.text)


print('\n' * 10 , '-' * 50  , '\n')

# 4. Écrivez un petit client en ligne de commande blog.py qui accepte ces commandes : 
#○ python blog.py lire 5 
#○ python blog.py creer "Titre" "Contenu" 
#○ python blog.py modifier 5 "Nouveau titre" 
#○ python blog.py supprimer 5




import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

headers = {"Content-Type": "application/json; charset=UTF-8"}

print("------ CLIENT BLOG ------")
print("1 - Lire un article")
print("2 - Créer un article")
print("3 - Modifier un article")
print("4 - Supprimer un article")

choix = input("Choisissez une commande : ")

# LIRE UN ARTICLE
if choix == "1":
    post_id = input("Entrez l'identifiant de l'article : ")

    reponse = requests.get(f"{BASE_URL}/posts/{post_id}",
                           headers=headers)

    print("Code :", reponse.status_code)
    print(reponse.json())

# CRÉER UN ARTICLE
elif choix == "2":
    titre = input("Entrez le titre : ")
    contenu = input("Entrez le contenu : ")

    nouvel_article = {"title": titre,"body": contenu,"userId": 1}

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

else:
    print("Commande invalide")