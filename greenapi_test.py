import requests

url = "https://7105.api.greenapi.com/waInstance7105344552/getChatHistory/065fbae767604236bfda1c1a8cb61a069e237796fb4545cca2"

payload = {
"chatId": "77073602160@c.us", 
"count": 10
}
headers = {
  'Content-Type': 'application/json'
}

response = requests.post(url, json=payload)

print(response.text.encode('utf8'))
