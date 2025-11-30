classe = [
    ["Alice", 20, 15.5],
    ["Bob", 19, 12.0],
    ["Charlie", 22, 16.0]
]
classe.sort(key=lambda ligne: ligne[2], reverse=True) 
print (classe)

notes = [etudiant[2] for etudiant in classe]
moyenne = sum(notes) / len(notes)
print(f"Moyenne : {moyenne}")

nom_recherche=input("entrez un nom a rechercher :").strip().lower()
for nom, age, note in classe:
    if nom_recherche in nom.lower ():
        print (f"{nom}({age}ans)-note :{note}")
    else :
        print("aucun etudiant trouve de se nom")


resultat = next((etudiant for etudiant in classe if etudiant[0] == nom_recherche), None)
print(resultat)

classe_copie = classe[:]
classe_copie[0][1] = 99  
print("Original modifié:", classe[0])

classe_dict = [
    {"nom": "Alice", "age": 15, "note": 16},
    {"nom": "Bob", "age": 14, "note": 12},
    {"nom": "Claire", "age": 16, "note": 18}
]
for etudiant in classe_dict:
    print(f"{etudiant['nom']} : {etudiant['note']}/20")

classe_dict = [{"nom": n, "age": a, "note": no} for n, a, no in classe]