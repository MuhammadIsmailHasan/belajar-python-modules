from post_and_comment import post
from post_and_comment import comment

if __name__ == "__main__" :
    base_endpoint =  "https://jsonplaceholder.typicode.com"
    print("Berikut adalah postingan hari ini: ")
    post.get_all_posts(base_endpoint)

    print("\nSilahkan pilih angka detail dari post")
    input_user = int(input("Masukkan angka post: "))

    post.get_post_by_id(input_user, base_endpoint)
    comment.get_comment_by_post_id(input_user, base_endpoint)