
PI = 3.14159
NAMA_PEMBUAT = "Muhammad Ismail Hasan"

def tambah(a, b):
    """ 
    ini adalah docstring.
    untuk dokumentasi fungsi.
    """
    return a + b

def kurang(a, b):
    """ 
    ini adalah docstring.
    untuk dokumentasi fungsi.
    """
    return a - b

def kali(a, b):
    """
    ini adalah docstring.
    untuk dokumentasi fungsi.
    """
    return a * b

def bagi(a, b):
    """ 
    ini adalah docstring.
    untuk dokumentasi fungsi.
    """
    if b == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan."
    return a / b

if __name__ == "__main__":
    print("Ini adalah modul, tidak bisa dijalankan langsung disini")