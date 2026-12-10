import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Affichez l'URL réellement appelée (reponse.url) pour vérifier la construction des paramètres. 


reponse = requests.get(f"{BASE_URL}/todos",
                       params={"userId": 3, "completed": "true"})

print("URL :", reponse.url)
print('-'*50)
print(reponse.json())



# 2. Récupérez toutes les tâches de l'utilisateur n°5 et affichez le nombre de tâches terminées et non terminées.

reponse = requests.get(f"{BASE_URL}/todos",params={"userId": 5})

taches = reponse.json()

terminees = sum(1 for tache in taches if tache["completed"])
non_terminees = sum(1 for tache in taches if not tache["completed"])

print("Nombre de tâches terminées :", terminees)
print("Nombre de tâches non terminées :", non_terminees)

print('-'*50)

# 3. Calculez, pour chacun des 10 utilisateurs, son pourcentage de tâches terminées. 
# Faites-le de deux façons : 


# a) une requête filtrée par utilisateur (10 appels) ; 

for user_id in range(1, 11):
    reponse = requests.get(f"{BASE_URL}/todos",params={"userId": user_id})

    taches = reponse.json()

    total = len(taches)
    terminees = sum(1 for tache in taches if tache["completed"])

    pourcentage = (terminees / total) * 100 if total > 0 else 0

    print(f"Utilisateur {user_id} : {pourcentage:.2f}% de tâches terminées")


print('-'*50)


# b) une seule requête /todos, puis un regroupement en Python

reponse = requests.get(f"{BASE_URL}/todos")
taches = reponse.json()

for user_id in range(1, 11):
    taches_utilisateur = [
        tache for tache in taches
        if tache["userId"] == user_id
    ]

    total = len(taches_utilisateur)

    terminees = sum(
        1 for tache in taches_utilisateur
        if tache["completed"]
    )

    pourcentage = (terminees / total) * 100 if total > 0 else 0

    print(f"Utilisateur {user_id} : {pourcentage:.2f}% de tâches terminées")

print('-'*50)

# 4. Comparez le temps d'exécution des deux méthodes avec le module time et 
# expliquez l'écart en deux phrases.

import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

# Méthode A : 10 requêtes
def methode_a():
    for user_id in range(1, 11):
        reponse = requests.get(
            f"{BASE_URL}/todos",
            params={"userId": user_id}
        )
        taches = reponse.json()

        total = len(taches)
        terminees = sum(1 for t in taches if t["completed"])
        pourcentage = (terminees / total) * 100 if total else 0

        print(f"Utilisateur {user_id} : {pourcentage:.2f}%")

# Méthode B : une seule requête
def methode_b():
    reponse = requests.get(f"{BASE_URL}/todos")
    taches = reponse.json()

    for user_id in range(1, 11):
        taches_utilisateur = [
            t for t in taches if t["userId"] == user_id
        ]

        total = len(taches_utilisateur)
        terminees = sum(1 for t in taches_utilisateur if t["completed"])
        pourcentage = (terminees / total) * 100 if total else 0

        print(f"Utilisateur {user_id} : {pourcentage:.2f}%")

# Mesure de la méthode A
debut = time.perf_counter()
methode_a()
temps_a = time.perf_counter() - debut

print("Temps méthode A :", temps_a, "secondes")

# Mesure de la méthode B
debut = time.perf_counter()
methode_b()
temps_b = time.perf_counter() - debut

print("Temps méthode B :", temps_b, "secondes")






print('-'*50)



# 5. Utilisez les paramètres _limit et _page pour afficher les articles 11 à 20 (page 2, 
# 10 par page).

reponse = requests.get(
    f"{BASE_URL}/posts",
    params={
        "_limit": 10,
        "_page": 2
    }
)

articles = reponse.json()

print("URL appelée :", reponse.url)

for article in articles:
    print(f"[{article['id']}] {article['title']}")