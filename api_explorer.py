import requests

print(f"\n **** Pokemon 1 **** ")

response_1 = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu")
pokemon_1 = response_1.json() #converts json into python
print (f"Name : {pokemon_1 ['name'] }")
print (f"Height: {pokemon_1 ['height'] }")
print (f"Weight: {pokemon_1 ['weight'] }")

type_1 = []
for item in pokemon_1["types"]:
    type_1.append(item['type'] ['name'])

print (f"Types: {', '.join(type_1)}")


print(f"\n **** Pokemon 2 **** ")
response_2 = requests.get ("https://pokeapi.co/api/v2/pokemon/bulbasaur")
pokemon_2 = response_2.json()

print (f"Name: {pokemon_2 ['name'] }")
print (f"Height: {pokemon_2 ['height'] }")
print (f"Weight: {pokemon_2 ['weight'] }")

type_2 = []
for item in pokemon_2["types"]:
    type_2.append(item['type'] ['name'])

print (f"Types: {', '.join(type_2)}")

print(f"\n **** Pokemon 3 **** ")
response_3 = requests.get ("https://pokeapi.co/api/v2/pokemon/charmeleon")
pokemon_3 = response_3.json()

print (f"Name: {pokemon_3 ['name'] }")
print (f"Height: {pokemon_3 ['height'] }")
print (f"Weight: {pokemon_3 ['weight'] }")

type_3 = []
for item in pokemon_3["types"]:
    type_3.append(item['type'] ['name'])

print (f"Types: {', '.join(type_3)}")


print(f"\n **** Pokemon 4 **** ")
response_4 = requests.get("https://pokeapi.co/api/v2/pokemon/pikacu")

if response_4.status_code == 404:
    print(f"Bad request: {response_4.status_code} pokemon 'pikacu' not found")

else:
    pokemon_4 = response_4.json()
    print (f"Pokemon: {pokemon_4['name']}, status: {response_4.status_code} ")

    