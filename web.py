import requests

response = requests.get("https://www.google.com")

data = response.__str__()


print(data.__str__())
print(response.headers)
print(response.content)