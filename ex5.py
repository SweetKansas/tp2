import requests
import time
import pandas as pd

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Appelez /users/999. Quel code de retour obtenez-vous ? 
# Que contient reponse.json() ? 

reponse = requests.get(f"{BASE_URL}/users/999")

print("Code retour :", reponse.status_code)
print("Contenu  :", reponse.json())

print('\n'  , '-' * 50  , '\n')


# 2. Modifiez get_user(user_id) (exercice 1) pour qu'elle renvoie None et affiche un 
# message clair si l'utilisateur n'existe pas. Utilisez reponse.raise_for_status() 
# dans un bloc try/except. 

def get_user(user_id):
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}",
                               timeout=2)

        reponse.raise_for_status()

        return reponse.json()

    except requests.exceptions.HTTPError:
        print(f"Erreur : l'utilisateur {user_id} n'existe pas ou la requête a échoué.")
        return None

    except requests.exceptions.Timeout:
        print("Erreur : le serveur met trop de temps à répondre.")
        return None

    except requests.exceptions.ConnectionError:
        print("Erreur : impossible de contacter le serveur.")
        return None


print(get_user(1))
print('\n'  , '-' * 50  , '\n')
print(get_user(999))



print('\n' * 5  , '-' * 50  , '\n')


# 3. Simulez une panne réseau en appelant une adresse inexistante 
# (https://jsonplaceholder.invalid). Interceptez l'exception 
# requests.exceptions.ConnectionError.

try:
    reponse = requests.get("https://jsonplaceholder.invalid",
                           timeout=2)

except requests.exceptions.ConnectionError:
    print("Erreur : impossible de se connecter au serveur.")



print('\n' * 5  , '-' * 50  , '\n')

# 4. Ajoutez un délai maximal (timeout=2) à toutes vos requêtes et 
# interceptez requests.exceptions.Timeout.

try:
    reponse = requests.get(f"{BASE_URL}/users/1",
                           timeout=2)

    print(reponse.json())

except requests.exceptions.Timeout:
    print("Erreur : le serveur met trop de temps à répondre.")



print('\n' * 5  , '-' * 50  , '\n')



tab = {
    "Situation" : [
        "Ressource introuvable",
        "Serveur injoignable",
        "Réponse trop lente",
        "Erreur serveur"
    ],

    "Exception ou code" : [
        "HTTP 404",
        "ConnectionError",
        "Timeout",
        "HTTP 5xx"
    ],

    "Réaction du script" : [
        "Renvoie None",
        "Renvoie une erreur et réessaie",
        "Renvoie une erreur et réessaie",
        "Attend et réessaie"
    ]
}

df = pd.DataFrame(tab)
print(df)


df.to_excel("tableau_erreurs.xlsx", index=False)