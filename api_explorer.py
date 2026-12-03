import requests

# List of Pokémon names to look up, including an intentional typo ('pikacu') to test 404 handling
pokemons_list = ['pikachu', 'bulbasaur', 'charmeleon', 'pikacu']

#Loop through each Pokemon name in the list
for name in pokemons_list:

    print(f"\n **** {name} **** ")

    #Send a GET request to the PokeAPI endpoint 
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")

    #Verify request succeed
    if response.status_code == 200:
        print(f"\nStatus:(succeeded {response.status_code})")

        #converts json into python
        data = response.json() 

        #Extract all type names (Some pokemon has more than 1 type)
        type_pokemon = []
        for item in data["types"]:
            type_pokemon.append(item['type'] ['name'])

        #Display the pokemon details
        print(f"Name : {data['name'] }")
        print(f"Height: {data['height'] }")
        print(f"Weight: {data['weight'] }")
        print(f"Types: {', '.join(type_pokemon)}")

    #handles missing Pokemon gracefully if it is not found 
    elif response.status_code == 404:
        print(f"Error: Pokemon {name} not found (Status {response.status_code}). Check your spelling!")



