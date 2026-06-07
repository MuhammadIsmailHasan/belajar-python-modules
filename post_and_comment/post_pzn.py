import requests
from post_and_comment import comment_pzn

def menu_post() :
    while (True) :
        print("== MENU POSTINGAN ==")
        print("1. Melihat semua post")
        print("2. Melihat post berdasarkan post id")
        print("3. Keluar")

        input_post = int(input("Pilihlah menu post: "))
        if input_post == 1 :
            tampilkan_post()
        elif input_post == 2 :
            input_post_id = int(input("Masukan post id: "))
            tampilkan_post_by_id(input_post_id)
            comment_pzn.menu_comment(input_post_id)
        elif input_post == 3 :
            break

def ambil_post () :
    response = requests.get("https://jsonplaceholder.typicode.com/posts")

    if response.status_code == 200 :
        posts = response.json()
        return posts
    else :
        return []

def tampilkan_post () :
    list_posts = ambil_post()

    print("=== BERIKUT ADALAH POST-POST ===")
    for post in list_posts :
        print("Post id: ", post["id"])
        print("Post title: ", post["title"])

def tampilkan_post_by_id (post_id) :
    response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")

    if response.status_code == 200 :
        post = response.json()
        print("Detail dari post dengan id ", post_id)
        print("Post id: ", post["id"])
        print("Post title: ", post["title"])
        print("Post body: ", post["body"])
    else :
        print("post dengan id tersebut tidak ada!")