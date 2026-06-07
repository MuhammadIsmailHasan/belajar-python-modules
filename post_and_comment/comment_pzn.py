import requests

def menu_comment(post_id) :
    while (True) :
        print("== MENU COMMENT ==")
        print("1. Melihat semua comment dari post ini")
        print("2. Melihat comment berdasarkan comment id")
        print("3. Keluar")

        input_comment = int(input("Pilihlah menu comment: "))
        if input_comment == 1:
            tampilkan_comment_by_post_id(post_id)
        elif input_comment == 2:
            input_comment_id = int(input("Masukan comment id: "))
            tampilkan_comment_by_id(post_id, input_comment_id)
        elif input_comment == 3:
            break

def ambil_comment_by_post_id(post_id) :
    response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}/comments")

    if response.status_code == 200:
        return response.json()
    else :
        return []

def tampilkan_comment_by_post_id(post_id) :
    list_comment = ambil_comment_by_post_id(post_id)

    print(f"-- ini adalah list comment dari post id {post_id}")
    for comment in list_comment:
        print("comment id: ", comment["id"])
        print("name: ", comment["name"])
        print("email: ", comment["email"])


def tampilkan_comment_by_id(post_id, comment_id) :
    response = requests.get(f"https://jsonplaceholder.typicode.com/comments/{comment_id}")

    if response.status_code == 200:
        comment = response.json()

        if comment["postId"] == post_id :
            print("comment id: ", comment["id"])
            print("name: ", comment["name"])
            print("body: ", comment["body"])
        else :
            print(f"comment dengan id {comment_id} pada post id {post_id} tidak ditemukan!")
    else :
        print(f"Comment dengan id {comment_id} tidak ditemukan!")
