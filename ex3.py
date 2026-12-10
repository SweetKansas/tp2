import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


#1. Écrivez une fonction afficher_article(post_id) qui affiche le titre de l'article, 
# le nom de son auteur et le nombre de commentaires.



def afficher_article(post_id):
    # Récupérer l'article
    article = requests.get(f"{BASE_URL}/posts/{post_id}").json()

    # Récupérer son auteur
    auteur = requests.get(
        f"{BASE_URL}/users/{article['userId']}").json()

    # Récupérer les commentaires de l'article
    commentaires = requests.get(
        f"{BASE_URL}/posts/{post_id}/comments").json()

    print("Titre :", article["title"])
    print("Auteur :", auteur["name"])
    print("Nombre de commentaires :", len(commentaires))

# Exemple : afficher l'article numéro 1
afficher_article(1)


print('-'*50)


# 2. Trouvez l'utilisateur dont les articles ont reçu le plus de commentaires au total. 
# Affichez son nom et ce total.

# Récupérer les données
utilisateurs = requests.get(f"{BASE_URL}/users").json()
articles = requests.get(f"{BASE_URL}/posts").json()
commentaires = requests.get(f"{BASE_URL}/comments").json()

# Initialiser le compteur pour chaque utilisateur
totaux = {u["id"]: 0 for u in utilisateurs}

# Compter les commentaires reçus par les articles de chaque utilisateur
for commentaire in commentaires:
    post_id = commentaire["postId"]

    article = next(p for p in articles if p["id"] == post_id)
    user_id = article["userId"]

    totaux[user_id] += 1

# Trouver le maximum
maximum = max(totaux.values())

for utilisateur in utilisateurs:
    if totaux[utilisateur["id"]] == maximum:
        print(utilisateur["name"], "-", maximum, "commentaires")


print('-'*50)

# 3. Pour l'utilisateur n°1, listez les domaines des e-mails des personnes ayant commenté 
# ses articles (partie après le @), sans doublon et triés par ordre alphabétique. 

# Récupérer les articles de l'utilisateur 1
articles_user1 = [article for article in articles if article["userId"] == 1]

# Récupérer les identifiants de ses articles
post_ids = [article["id"] for article in articles_user1]

# Récupérer les domaines des e-mails des commentateurs
domaines = set()

for commentaire in commentaires:
    if commentaire["postId"] in post_ids:
        email = commentaire["email"]
        domaine = email.split("@")[1]
        domaines.add(domaine)

# Afficher les domaines triés
for domaine in sorted(domaines):
    print(domaine)



print('-'*50)
print('\n')

# 4. Optimisez votre script : chaque route ne doit être appelée qu'une seule fois. Indiquez 
# en commentaire combien de requêtes HTTP votre version finale envoie.


import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Récupération des 3 ressources : 3 requêtes HTTP au total
utilisateurs = requests.get(f"{BASE_URL}/users")
articles = requests.get(f"{BASE_URL}/posts")
commentaires = requests.get(f"{BASE_URL}/comments")

# Vérifier que les requêtes ont réussi
utilisateurs.raise_for_status()
articles.raise_for_status()
commentaires.raise_for_status()

utilisateurs = utilisateurs.json()
articles = articles.json()
commentaires = commentaires.json()

# Créer des dictionnaires pour retrouver rapidement les données
users_by_id = {u["id"]: u for u in utilisateurs}
posts_by_id = {p["id"]: p for p in articles}

# Compter les commentaires par article
commentaires_par_article = {}

for commentaire in commentaires:
    post_id = commentaire["postId"]
    commentaires_par_article[post_id] = (
        commentaires_par_article.get(post_id, 0) + 1
    )

# EXERCICE 1 : afficher un article
def afficher_article(post_id):
    article = posts_by_id.get(post_id)

    if article is None:
        print("Article introuvable")
        return

    auteur = users_by_id[article["userId"]]
    nombre = commentaires_par_article.get(post_id, 0)

    print("Titre :", article["title"])
    print("Auteur :", auteur["name"])
    print("Nombre de commentaires :", nombre)

afficher_article(1)

# EXERCICE 2 : utilisateur ayant le plus de commentaires
totaux = {u["id"]: 0 for u in utilisateurs}

for article in articles:
    user_id = article["userId"]
    post_id = article["id"]

    totaux[user_id] += commentaires_par_article.get(post_id, 0)

maximum = max(totaux.values())

print("\nUtilisateur(s) ayant le plus de commentaires :")

for user_id, total in totaux.items():
    if total == maximum:
        print(users_by_id[user_id]["name"], "-", total, "commentaires")

# EXERCICE 3 : domaines des commentateurs de l'utilisateur 1
post_ids_user1 = {
    article["id"]
    for article in articles
    if article["userId"] == 1
}

domaines = {
    commentaire["email"].split("@")[-1]
    for commentaire in commentaires
    if commentaire["postId"] in post_ids_user1
}

print("\nDomaines des e-mails des commentateurs de l'utilisateur 1 :")

for domaine in sorted(domaines):
    print(domaine)