import base64
from http.client import responses
from dotenv import load_dotenv
import requests
import os

load_dotenv('.env')
CLIENT_ID=os.getenv('CLIENT_ID')
CLIENT_SECRET=os.getenv('CLIENT_SECRET')

# creating a token for spotify
def access_token():
    try:
        # combine client id and client_secret
        credentials = f"{CLIENT_ID}:{CLIENT_SECRET}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        response = requests.post('https://accounts.spotify.com/api/token',
            headers={'Authorization': f'Basic {encoded_credentials}'},
            data={'grant_type': 'client_credentials'})
        # print("Token Generated Successfully...")
        return  response.json()['access_token']
    except Exception as e:
        print("Error in Token Generation...",e)

# Latest releases in spotify
def get_new_release():
    try:
        token=access_token()
        header={'Authorization':f'Bearer {token}'}
        Param={'limit':50}
        response=requests.get('https://api.spotify.com/v1/browse/new-releases',headers=header,params=Param)
        if response.status_code==200:
            # print(response.json())
            data=response.json()
            release=[]
            albums=data['albums']['items']
            for i in albums:
                a={
                    'album_name':i['name'],
                    'Release_date':i['release_date']
                }
                # release.append(a)
                print(a)
    except Exception as e:
        print("Error in latest release data fetching...",e)

# print(access_token())
get_new_release()
