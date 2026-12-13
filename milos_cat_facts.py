import tkinter as tk
import requests
from PIL import Image, ImageTk
import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO

def get_cat():
    response = requests.get("https://catfact.ninja/fact")

    if response.status_code == 200:
        data = response.json()
        fact_label.config(text=data["fact"])

    image_response = requests.get("https://cataas.com/cat")
    image = Image.open(BytesIO(image_response.content))
    image = image.resize((300, 300))

    photo = ImageTk.PhotoImage(image)

    image_label.config(image=photo)
    image_label.image = photo

root = tk.Tk()
root.title("Milo's Cat Facts")

title_label = tk.Label(root, text="Milo's Cat Facts", font=("Arial", 16))
title_label.pack(pady=10)

image_label = tk.Label(root)
image_label.pack()

fact_label = tk.Label(root, text="", wraplength=400)
fact_label.pack(pady=10)

button = tk.Button(root, text="Get Cat Fact", command=get_cat)
button.pack(pady=10)

get_cat()

root.mainloop()