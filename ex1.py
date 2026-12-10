import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Exécutez le code ci-dessus et identifiez le type Python renvoyé par reponse.json(). 

reponse = requests.get(f"{BASE_URL}/users/1")

print(reponse.status_code) 
print(reponse.json())

print('-'*50,'\n')


# 2. Affichez uniquement le nom, l'e-mail et la ville de l'utilisateur n°1. 

u1 = reponse.json()

print("Nom :", u1["name"])
print("E-mail :", u1["email"])
print("Ville :", u1["address"]["city"])

print('-'*50,'\n')


# 3. Écrivez une fonction get_user(user_id) qui renvoie le dictionnaire d'un utilisateur. 

def get_user(user_id) :
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()

u1 = get_user(1)
print(u1)



reponse = requests.get(f"{BASE_URL}/users")
users = reponse.json()

print('-'*50,'\n')

# 4. Récupérez la liste complète des utilisateurs (/users) et 
# affichez une ligne par utilisateur, au format : [id] Nom - entreprise. 

for u in users:
    identifiant = u["id"]
    nom = u["name"]
    entreprise = u["company"]["name"]

    print(f"[{identifiant}] {nom} - {entreprise}")