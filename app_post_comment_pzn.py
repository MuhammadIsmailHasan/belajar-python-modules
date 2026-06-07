from post_and_comment import post_pzn
from post_and_comment import comment_pzn


if __name__ == "__main__":
    while True :
        print("== APLIKASI POST DAN COMMENT ==")
        print("1. Untuk melihat semua post")
        print("2. Untuk keluar")

        input_user = int(input("Pilihlah menu utama: "))
        if input_user == 1 :
            post_pzn.menu_post()
        elif input_user == 2 :
            break