import requests
import pytest
URL='https://api.pokemonbattle.ru'
TOKEN='fde2b433cbc0c95287745af15074ca13'
HEADER={ 'Content-Type' : 'application/json'}
TRAINER_ID=38102

def test_treiners_id():
    response_get=requests.get(url=f'{URL}/v2/trainers' ,params={'trainer_id':TRAINER_ID},headers=HEADER)
    assert response_get.json()['data'][0] ['trainer_name'] == 'Semank45'


def test_treiners_statysCode():
    response=requests.get(url=f'{URL}/v2/trainers', headers=HEADER)
    assert response.status_code == 200

