import requests

def get_comment_by_post_id(post_id, base_endpoint) :
    response = requests.get(f"{base_endpoint}/posts/{post_id}/comments")
    comments = response.json()

    print("\nit's have comments --")
    for index, comment in enumerate(comments, start=1) :
        print(f"{index}. {comment['name']} ({comment['email']}) : {comment['body']}\n")