import tkinter as tk

def klik_saya():
    print("Tombol diklik")

# Buat window
window = tk.Tk()
window.title("Contoh Program kelas x-5")

# Buat tombol
button = tk.Button(window, text="Klik Saya", command=klik_saya)
button.pack(padx=20, pady=20)

# Jalankan event loop
window.mainloop()