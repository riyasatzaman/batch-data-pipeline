#this is a test

pika = ["Pikachu", 25, "Electric"]
charmander = ["Charmander", 4, "Fire"]
bulbasaur = ["Bulbasaur", 7, "Grass"]
squirtle = ["Squirtle", 8, "Water"]

pokemon = [pika, charmander, bulbasaur, squirtle]
for p in pokemon:
    if p == charmander:
        print("Fire type!")
    elif p == bulbasaur:
        print("Grass type!")
    elif p == squirtle:
        print("Water type!")
    elif p == pika:
        print("Electric type!")
    elif p == squirtle:
        print("Water type!")
        
    print(p[2])
    
