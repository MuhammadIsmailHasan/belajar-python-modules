import requests

def get_all_posts(base_endpoint) :
    response = requests.get(f"{base_endpoint}/posts")
    posts = response.json()

    for post in posts :
        print(f"{post['id']}. {post['title']}")


def get_post_by_id(post_id, base_endpoint) :
    response = requests.get(f"{base_endpoint}/posts/{post_id}")

    if response.status_code == 200 :
        post = response.json()
        print(f"{post['id']}. {post['title']}. \nIsi post: {post['body']}")
    else :
        print("Post tersebut tidak tersedia")
