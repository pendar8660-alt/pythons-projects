import requests

def payamak():
    api_key = '35666E7A514441374C6D773266306E4F6A4C45704471686D325A356C4F6D3877526E6F4C7A5552534A65513D'
    url = f'https://api.kavenegar.com/v1/{api_key}/sms/send.json'

    headers = {
        "Accept": "application/json"
    }

    response = requests.get(
        "https://icanhazdadjoke.com/",
        headers=headers
    )

    joke = response.json()["joke"]

    params = {
        "receptor":"09022424638",
        "message": joke
    }

    result = requests.post(url,
data=params)
    
    print(joke)

payamak()