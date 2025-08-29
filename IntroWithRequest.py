import requests
url = "https://www.britannica.com/History-Society"
response = requests.get(url)
print(response)