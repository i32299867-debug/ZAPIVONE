import tkinter as tk
from PIL import Image, ImageTk

mani_rich = 0.0
vipito = 0.0
vodichka = 5.0

def on_click_1():
    global vipito
    global vodichka
    if vodichka >= 0:
        vipito += 0.10
        vodichka -= 0.10
        print(f"kot popil vodichki! ostalos {vodichka}")

    else:
        print("net vodichki")


def on_click_2():
    global mani_rich
    global vodichka
    if mani_rich >= 1.0:
        mani_rich -= 1.0
        print(f"ti potratil 1 $! ostalos {mani_rich}")
        vodichka += 1.0

    elif mani_rich == 0:
        mani_rich = 0
        print("gde dengi?")

def on_click_3():
    global mani_rich
    mani_rich += 1.0
    print("vi zarabotali dollar")

app = tk.Tk()
app.title("zapivone")
app.geometry("800x600")

btn = tk.Button(app, text="popit vodichki", command=on_click_1)
btn.pack()

btn_buy = tk.Button(app, text="zakypit vodichki", command=on_click_2)
btn_buy.pack()

btn_earn = tk.Button(app, text="zarabotat deneg", command=on_click_3)
btn_earn.pack()

img = Image.open("images.jpg")
pic = ImageTk.PhotoImage(img)

tk.Label(app, image=pic).pack()

status_label = tk.Label(app, text=f"Водичка: {vodichka} | Деньги: {mani_rich}$", font=("Arial", 14))
status_label.pack(pady=10)

app.mainloop()
