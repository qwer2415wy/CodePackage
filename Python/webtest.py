import requests
import json

url = "Your_URL_HERE"

data = {"Coin": "BTC-USDT-SWAP", "L/S": "L", "Price": "57120" , "O/C": "O"}

requests.post(url, data=json.dumps(data), headers={"Content-Type":"application/json"})