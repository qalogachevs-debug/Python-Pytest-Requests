import requests
URL='https://api.pokemonbattle.ru'
TOKEN='fde2b433cbc0c95287745af15074ca13'
HEADER={ 'Content-Type' : 'application/json','trainer_token':TOKEN}
TRAINER_ID=38102
body_create={ 
    "name": "Бульбазавр",
    "photo_id": -1}

response_create=requests.post(url=f'{URL}/v2/pokemons', headers=HEADER,json=body_create)
print(response_create.text)
pokemon_id=response_create.json()['id']
body_name={
   "pokemon_id": pokemon_id,
    "name": "АГАГАшенька",
    "photo_id": -1
    }
response_name=requests.patch(url=f'{URL}/v2/pokemons', headers=HEADER,json=body_name)
print(response_name.text)
body_pokebol= {"pokemon_id": pokemon_id}
response_porebol=requests.post(url=f'{URL}/v2/trainers/add_pokeball', headers=HEADER,json=body_pokebol)
print(response_porebol.text)