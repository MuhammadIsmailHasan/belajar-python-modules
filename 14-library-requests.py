import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
if response.status_code == 200 :
    data = response.json()
    print(f"title data: {data['title']}")
    print()
    print(f"body data: {data['body']}")
else :
    print("error response")