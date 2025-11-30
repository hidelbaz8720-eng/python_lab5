etudiants = ["Alice", "Bob", "Charlie"]

etudiants.append("Diane")
etudiants.insert(1, "Eve")
etudiants.remove("Bob")
dernier = etudiants.pop()
print(dernier) 
print(etudiants[0])  
print(etudiants[2]) 
print(etudiants[-1]) 
print(etudiants[-2]) 

notes = [12, 15, 9, 18, 14, 16]

print(notes[1:4])   # [15, 9, 18]
print(notes[:3])    # [12, 15, 9]  (début implicite 0)
print(notes[3:])    # [18, 14, 16] (fin implicite len)
print(notes[::2])   # [12, 9, 14]   (un élément sur deux)
print(notes[::-1]) 
print(etudiants) 